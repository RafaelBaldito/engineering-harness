# Engineering Harness

A reconstructed V1 harness combining five manually invoked RPI skills in `.agents/` with the vendored Engineering Rules package in `engineering/`. Start with [AGENTS.md](AGENTS.md), the [skills documentation](.agents/README.md), and the [rules package](engineering/README.md). Select rules using package precedence and actual project facts; profiles are documentation conventions, not enforcement.

The repository release is **1.0.0**. Component labels remain RPI Skills **1.0.0 candidate** and Engineering Rules **0.1.0 candidate with unreleased reconciliation**; component versions are independent of the repository version.

The `.agents/` directory includes reusable skill evaluations, templates and validation; `engineering/` contains rules, knowledge, examples, profiles, references and its manifest. The [skill validation](.agents/VALIDATION.md) and [rules validation](engineering/VALIDATION.md) record the local smoke test and its limitations. Corporate parity, Devin permission behavior and prior Git history remain unverified. The owner confirmed the rights needed to publish the remaining content. The repository is distributed under the [MIT License](LICENSE).

For the V2 candidate installation manifest, external package option and manual fallback, see the [skills installation instructions](.agents/README.md#v2-installation-manifest).

Do not commit, push, merge or deploy without authorization.
