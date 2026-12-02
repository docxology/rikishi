# Working on the Rikishi manuscript

- Use the [manuscript index](README.md) for the numbered offline companion and
  the [native research source](native/rikishi.md.in) for the full paper. Edit
  each edition’s bibliography and configuration with its owning source.
- Follow the [fixture build](README.md#build-the-offline-companion) for the
  asserted-edge example. Follow the [native manuscript recipe](../publication/manuscript.md)
  for research editions that consume independently verified campaign receipts.
- When manuscript inputs change, run the relevant build in a separate
  checkout and keep the new verification with its source revision. Preserve the
  input digests and outputs recorded for past editions.
