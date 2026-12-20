# Working on Rikishi development guides

- Use the [development index](README.md) to route contribution, roadmap,
  qualification, and testing questions. Tie [current-state claims](current-state.md)
  to the source revision and artifact reviewed. Preserve dated workflow reviews
  with their original scope.
- Check commands against the [Makefile](../../Makefile) and [testing guide](testing.md).
  `make portable` uses the portable pytest selection with prepared public inputs.
  The full `make check` gate follows the native [workstation workflow](contributing.md#workstation-admission-and-isolated-tests).
- Record the interpreter, actual test selectors, and outcomes when updating
  qualification claims. Keep each run’s temporary directory and negative-control
  evidence with that run. [Verification](../methods/verification.md#software-and-package-qualification)
