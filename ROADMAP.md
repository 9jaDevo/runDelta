# runDelta roadmap

The [changelog](CHANGELOG.md) describes the current build. The ideas below are open for discussion. Pick one and open a feature request so people can coordinate.

## Small first contributions

- **Version output** — Add `rundelta --version` using installed package metadata. Verify that asking for the version creates no project files.
- **Filter history** — Let users limit output to the most recent N runs. Test empty histories, invalid limits and ordering.
- **Markdown summaries** — Export a compact measurement table for pull requests. Escape pipes and line breaks in metric names.

## Larger projects

- **Repeated comparisons** — Support warmups and multiple samples. Report median wall time, spread and failures. Make it clear how many times the command will execute.
- **JSON export** — Define a versioned format with units and explicit missing values. Make inclusion of captured output opt-in.
- **Report accessibility** — Review contrast, keyboard navigation and narrow screens. Keep reports usable offline.

For a new idea, describe a real command you run and the decision you want the comparison to support. See [Contributing](CONTRIBUTING.md).
