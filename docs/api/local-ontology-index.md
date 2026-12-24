# Local ontology index

Import `OntologyIndex` from `rikishi.ontology`. Give it a SQLite path, then
call `build(source_dir)` to index a local directory of Standard Upper Ontology
Knowledge Interchange Format (SUO-KIF) files. The
build returns counts and parse diagnostics. The
[ontology query guide](../sumo/ontology-analysis.md#building-an-index) covers
which files the index admits.

`term(name)` opens the existing index read-only. It raises
`FileNotFoundError` if the database file is missing and `KeyError` if the
term is absent. The result contains:

- `documentation` and `formulas`, with the source-relative filename and
  starting line of each record.
- `parents` and `children`, which report direct indexed `instance`,
  `subclass`, and `subrelation` edges. Each row gives a `name` and `relation`.
- Up to 100 formula rows and 200 distinct child rows. Check
  `formulas_total`, `formulas_truncated`, `children_total`, and
  `children_truncated` to tell whether the result shows every row.
  Use the [formula search](../sumo/ontology-analysis.md#corpus-pages)
  for paginated corpus inspection.

Run the [offline companion fixture](../manuscript/README.md#build-the-offline-companion)
to build an invented catalog and inspect two direct asserted edges. The
fixture writes `output/data/catalog-index.json` with the formula count, the
retrieved edges, and source locations for the implication and documentation.
Its Graphviz image shows the two retrieved edges. The quantified implication
remains available in the formula text and does not add a direct parent edge.
