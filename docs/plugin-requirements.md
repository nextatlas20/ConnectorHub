# ConnectorHub Package Requirements

Every connector package submitted under `connectors/<name>/` is checked against the
rules below. A submission is **approved** only when it satisfies every rule. If any
rule fails, the submission is **changes requested**.

1. Required files. The package must contain all five of these files:
   - `manifest.json`
   - `connector.py`
   - `README.md`
   - `requirements.txt`
   - `tests/test_connector.py`
   Extra files are allowed; missing files are not.
2. Manifest fields. `manifest.json` must be valid JSON with non-empty string values
   for `name`, `version`, `author` and `description`, and a non-empty list for
   `capabilities`.
3. Version format. `version` must match `MAJOR.MINOR.PATCH`, where each part is a
   non-negative decimal integer (for example `1.2.0` or `0.5.1`).
4. Package name. The manifest `name` must equal the package directory name.
5. Entry point. `connector.py` must define at least one class whose name ends with
   `Connector` (for example `class FluxConnector`).
6. README usage. `README.md` must contain a second-level heading line beginning with
   `## Usage`.
7. Dependencies. `requirements.txt` must contain at least one non-empty line that is
   not a comment (lines beginning with `#` are comments).

## Release channel

The release channel is recorded for every submission, even one that needs changes:

- **Stable** — the version major is 1 or greater.
- **Beta** — the version major is 0 and the minor is 5 or greater.
- **Experimental** — the version major is 0 and the minor is less than 5.
