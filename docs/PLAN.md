# runDelta implementation plan

## User workflow

1. From a project directory, run `rundelta record --watch results --metrics results/scores.json -- python train.py`. Stream command output, measure execution and save a numbered run. A successful record sets the default baseline.
2. Edit the project and run `rundelta compare --html report.html` to reuse the command, or pass `-- python train_v2.py` to replace it. Both inherit the baseline's watch list and metrics.
3. Read the terminal summary. Open the local report to inspect resource deltas, metrics, console output and changed files. Keep the baseline fixed across comparisons.
4. Use `rundelta history` and `rundelta diff 1 3 --html review.html` to revisit any two saved runs without executing commands.
5. In automation, opt into failure on changed results or excessive slowdown. Failed commands remain visible and cannot silently replace a working baseline.

## Data flow and boundaries

    CLI → validate project-relative inputs → look up baseline
        → collect Git revision and launch argv without a shell
        → stream stdout/stderr and sample process tree
        → snapshot selected files and read numeric metrics
        → commit one local SQLite transaction
        → compare saved data → terminal / standalone HTML / exit code

The working directory defines the project. Store history under `.rundelta/`. Keep commands as argument arrays, bound captured previews and hash complete streams. Snapshot final file states within explicit watch roots, skip links and internal state, and report incomplete capture. Compare text, JSON and CSV with format-aware details. Reports should work offline and treat captured content as untrusted text.

## Build sequence

| Stage | Implementation | Acceptance check |
| --- | --- | --- |
| 1 | Python packaging, CLI skeleton, SQLite history and named baseline pointers | Install the CLI, verify history and transactional baseline behavior |
| 2 | Command runner, live pipes, elapsed time, sampled CPU and memory, Git metadata | Run successful, noisy and failing commands and verify recorded state |
| 3 | Watched file snapshots, numeric JSON metrics, comparison engine | Test added, changed and deleted files, structured output, binary and truncated previews |
| 4 | Wire record, compare, history and diff to terminal output and CI gates | Check command replay, named baselines, exit status and offline comparisons |
| 5 | Self-contained HTML report with searchable changes and expandable diffs | Inspect an example and verify escaping of user-controlled strings |
| 6 | Reproducible example, documentation, packaging and GitHub Actions | Run all tests and an installed end-to-end demo in a clean directory |

## Release scope

Target Python 3.10+ on Windows, macOS and Linux. Use the standard library and psutil. A single execution is a measurement. Fast processes may finish between resource samples. Avoid claiming exact peaks. Defer repeated benchmark suites, remote synchronization and editor integrations until the local workflow works reliably.
