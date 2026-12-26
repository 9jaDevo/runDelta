# Changelog

## 0.1.0 (unreleased)

### First version

- Record commands under named baselines and replay them with `compare`. Failed or incomplete runs leave the baseline intact.
- Compare wall time, sampled CPU time, peak resident memory and numeric JSON metrics.
- Check stdout, stderr and selected files for changes. Review text, JSON and CSV differences in the terminal or a standalone HTML report.
- Browse project-local SQLite history and compare saved runs without launching a command.
- Fail automated checks on result changes or a configurable slowdown.

### Known limits

Timing covers one execution per run. Short processes can finish between samples. See the [measurement and preview limits](README.md#storage-and-measurement-limits) before interpreting a comparison.
