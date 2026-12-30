"""Independent checks for the core query's captured inputs and disclosure."""

import hashlib
import json
from pathlib import Path

from rikishi.runtime_artifacts import (
    ProverKind,
    jar_classes_sha256,
    load_capture,
    read_regular,
    verified_bytes,
)
from rikishi.runtime_context import CONTRADICTORY_CORE_BINDINGS, CONTRADICTORY_VAMPIRE_BINDINGS
from rikishi.runtime_results import ExpectedATPInvocation, verify_invocation
from rikishi.runtime_tptp import parse_tptp


def assert_core_disclosure(root: Path, log: Path, report: dict, prover: ProverKind) -> None:
    directory = log.with_suffix(".log.artifacts")
    assert report["capture"] == str(directory / "capture.json")
    assert report["prover"] == prover
    capture = load_capture(directory / "capture.json", report["invocation_id"])
    env = json.loads((root / ".rikishi/runtime/environment.json").read_text())
    binary = (root / ".rikishi/upstream/eprover/PROVER/eprover" if prover == "e"
              else root / ".rikishi/runtime/vampire")
    verify_invocation(capture, ExpectedATPInvocation(
        report["invocation_id"], binary, report["provenance"], prover=prover,
    ))
    jar = Path(env["SIGMA_SRC"]) / "build/sigmakee.jar"
    config = Path(env["SIGMA_HOME"]) / "KBs/config.xml"
    inputs = {
        "prover_sha256": hashlib.sha256(read_regular(binary)).hexdigest(),
        "sigma_classes_sha256": jar_classes_sha256(jar),
        "sumo_lock_sha256": hashlib.sha256(read_regular(root / "config/sumo.lock.json")).hexdigest(),
        "profile_config_sha256": hashlib.sha256(read_regular(config)).hexdigest(),
    }
    assert {key: capture.provenance[key] for key in inputs} == inputs
    assert capture.provenance["sigma_jar_sha256"] == hashlib.sha256(read_regular(jar)).hexdigest()

    # The pinned core translation must still match completely on a relocated mount.
    background, = capture.includes
    data = verified_bytes(background, directory)
    statements = parse_tptp(data.decode("utf-8"))
    payload = "\n".join(statement.text for statement in statements).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    assert len(statements) == 36697
    assert digest == "ab478bdfc42d614399c8e016a3bfbfc36f9a4578d029e8ac56bbf23144c959df"

    registered = CONTRADICTORY_CORE_BINDINGS if prover == "e" else CONTRADICTORY_VAMPIRE_BINDINGS
    assert inputs["sigma_classes_sha256"] == registered["sigma_classes_sha256"]
    assert inputs["sumo_lock_sha256"] == registered["sumo_lock_sha256"]
    if inputs == registered:
        assert report["negative_control_context"] == "contradictory_translated_axioms_previously_observed"
        assert report["negative_control_context_binding"] == {
            "scope": "complete_translated_background_statement_sequence",
            "fingerprint_policy": "tptp-statement-text-newline-join-v1",
            "sha256": digest,
            "count": len(statements),
        }
    else:
        # The config contains absolute installation paths. A local build may also
        # have different executable bytes. Neither inherits a historical receipt.
        assert report["negative_control_context"] == "unknown"
        assert report["negative_control_context_binding"] is None
