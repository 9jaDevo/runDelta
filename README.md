# ![runDelta](assets/banner.svg)

[Quick start](#try-it-with-the-included-example) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)

**See what changed when your program ran.** Record a working command, edit the code and compare the next execution against the original. runDelta displays timing, sampled CPU and memory, command output, selected files and custom metrics together.

```sh
rundelta record -- python train.py
# Edit train.py
rundelta compare --html report.html
```

![runDelta comparing two order-processing algorithms](docs/preview.png)

## Try it with the included example

Use Python 3.10 or newer. From this repository, install into a virtual environment.

```sh
python -m venv .venv
```

Activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then run these commands.

```sh
python -m pip install .
rundelta record --name orders --watch demo-output --metrics demo-output/metrics.json -- python examples/orders.py before
rundelta compare --name orders --html report.html -- python examples/orders.py after
```

Open `report.html` in a browser. The first implementation scans the order list once per customer. The second counts all 120,000 orders in one pass. Check that `passes` fell from 300 to 1 and `totals.csv` is absent from the list of changes. The CSV should be byte-for-byte identical. Actual timings vary by machine and run.

The HTML works offline. Use the filter to search file names or diff text and expand a change to see the lines involved.

## Everyday workflow

| Command | Effect |
| --- | --- |
| `rundelta record -- PROGRAM ARGS` | Run a command and set the default baseline on success |
| `rundelta compare` | Run the baseline's saved command again in the current environment |
| `rundelta compare -- PROGRAM ARGS` | Compare a different command against that baseline |
| `rundelta history` | List saved run IDs, times, exit codes, baseline names and commands |
| `rundelta diff 1 3 --html review.html` | Compare two IDs from history without executing either command |

Use `--name NAME` with both record and compare to maintain independent baselines. A new successful record moves the named baseline. Older runs remain in history. Comparisons and failed recordings leave the baseline in place.

Place runDelta options before `--`. Everything after it belongs to your program. runDelta launches the executable directly. For pipelines and shell built-ins, put your commands in a script and run the script with its interpreter. Use `--quiet` on record or compare to suppress live child output while still capturing it.

## Files and experiment metrics

```sh
rundelta record --watch results --watch predictions.csv --metrics scores.json -- python evaluate.py
rundelta compare --html evaluation.html
```

- Repeat `--watch` for project-relative files or directories. runDelta snapshots their final state after each command. Missing files count as absent. The command is responsible for refreshing outputs, so remove stale data in your own workflow. Keep reports outside watched directories.
- runDelta compares full byte digests. It formats JSON with sorted keys and CSV as arrays of fields for review. Formatting-only differences still count as changes. Binary data with null bytes in the preview gets a size summary.
- Use `--metrics` for a flat JSON object of finite numbers, for example `{"accuracy": 0.934, "loss": 0.12}`. Custom deltas are absolute. A change from 0.91 to 0.93 appears as +0.02.
- Compare inherits the capture settings of its baseline. To change them, record a new baseline. An incomplete capture cannot set a baseline.

## Automated checks

```sh
rundelta record --watch results -- python evaluate.py
rundelta compare --fail-on-change --max-slowdown 20 --html check.html
```

Use a deterministic command for output checks. Timestamps and random progress messages also count as differences.

| Condition | Exit status |
| --- | --- |
| Successful command and all enabled checks pass | 0 |
| `--fail-on-change` finds changed streams, files, metrics or exit code | 1 |
| `--max-slowdown 20` finds a wall time increase greater than 20% | 1 |
| Invalid arguments, missing baseline or incomplete capture | 2 |
| Program exits with an error during record or compare | Program exit code takes precedence over checks |

Both checks also work with `diff`. Without checks, a read-only diff of two complete snapshots returns success even if the original commands failed.

## Storage and measurement limits

runDelta stores SQLite history in `.rundelta/` under the current directory. The database includes command arguments, Git HEAD when available, output previews, watched file previews and custom metrics. A Git revision does not capture uncommitted changes. Only replay commands from trusted histories. Review reports before sharing them, as commands and output may contain private data.

- The preview limit is 32 KiB per file or stream. runDelta hashes the complete content. Large inline diffs are abbreviated. At most 500 files and a 64 KiB metrics file are supported per run.
- Wall time includes process startup and excludes artifact scanning. runDelta samples CPU time and resident memory across the visible process tree at roughly 25 ms intervals. Short-lived children and memory spikes may be missed. Shared memory may count more than once. Missing samples display as `n/a`.
- Each run is one observation. Repeat measurements under similar conditions before drawing performance conclusions. Prefer noninteractive commands that wait for their children to finish.

## Development

```sh
python -m pip install -e .
python -m unittest discover -v
```

The [implementation plan](docs/PLAN.md) explains the workflow and component boundaries. GitHub Actions runs the tests and example on Windows, macOS and Linux. The only runtime dependency is psutil.

## Community

Start with the [contributor guide](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md). For sensitive issues, follow the [security policy](SECURITY.md).
