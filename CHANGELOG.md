# Changelog

## 0.2.0 - 2026-12-29

### Share comparisons in pull requests

- Export a Markdown table with `rundelta compare --markdown summary.md` or `rundelta diff 1 2 --markdown summary.md`. The summary includes measurements, custom metrics and change counts. It omits command arguments and captured output. Review metric names and values before sharing. [#16](https://github.com/adityaprasad-01/runDelta/pull/16) by [GodBoii](https://github.com/GodBoii)

### CLI and report improvements

- Check the installed version with `rundelta --version`. [#11](https://github.com/adityaprasad-01/runDelta/pull/11) by [Marzykun](https://github.com/Marzykun)
- Show the five most recent runs with `rundelta history --limit 5`. Omitting the flag still lists all runs. [#12](https://github.com/adityaprasad-01/runDelta/pull/12) by [Marzykun](https://github.com/Marzykun)
- Keep **Expand all** and **Collapse all** in sync with visible changes after filtering or toggling individual entries in the offline report. [#15](https://github.com/adityaprasad-01/runDelta/pull/15) by [bvk4329-sudo](https://github.com/bvk4329-sudo)
- Try a reproducible `--fail-on-change` example with instructions for checking exit codes in Bash and PowerShell. [#10](https://github.com/adityaprasad-01/runDelta/pull/10) by [Saadia751](https://github.com/Saadia751)

## 0.1.0 - 2026-12-27

### First version

Record commands under named baselines and replay them with `compare`. Failed or incomplete runs leave the baseline intact.

Compare wall time, sampled CPU time, peak resident memory and numeric JSON metrics.

Check stdout, stderr and selected files for changes. Review text, JSON and CSV differences in the terminal or a standalone HTML report.

Browse project-local SQLite history and compare saved runs without launching a command.

Fail automated checks on result changes or a configurable slowdown.

### Known limits

Timing covers one execution per run. Short processes can finish between samples. See the [measurement and preview limits](README.md#storage-and-measurement-limits) before interpreting a comparison.
