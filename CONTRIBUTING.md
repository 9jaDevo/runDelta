# Contributing to runDelta

A small reproducible bug report, clearer example or regression test is a great first contribution. See the [roadmap](ROADMAP.md) for ideas and follow the [code of conduct](CODE_OF_CONDUCT.md).

## Try the project locally

Fork the repository, clone your fork and open its root. Use Python 3.10 or later.

```sh
python -m venv .venv
```

Activate with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then run the following commands.

```sh
python -m pip install -e .
python -m unittest discover -v
rundelta --help
```

Try the [order-counting example](README.md#try-it-with-the-included-example). The two algorithms should produce identical CSV files, even though stdout and the number of passes change.

## Find your way around

| Area | Files under `rundelta/` |
| --- | --- |
| Arguments and exit codes | `cli.py` |
| Execution, resource sampling and stream previews | `runner.py`, `capture.py` |
| Watched files and numeric metrics | `artifacts.py` |
| SQLite history and baseline updates | `store.py` |
| Comparison logic and HTML rendering | `compare.py`, `report.py`, `report.html` |

## Submit a change

1. Search existing issues. For a larger change, share a proposed command and expected output before implementing it.
2. Create a focused branch, for example `git switch -c fix/history-filter`.
3. Include a regression test for behavior changes. Use a temporary directory for history and generated files. Avoid assertions that depend on exact timings.
4. Run the test suite and describe what you verified in the pull request. For visual changes include a screenshot using synthetic data.
5. Review your diff for private output, command arguments and local paths. Keep the application template `rundelta/report.html` separate from generated reports.

For suspected vulnerabilities, follow [Security](SECURITY.md). Contributions are distributed under the project's [MIT license](LICENSE).
