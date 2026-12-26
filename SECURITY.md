# Security policy

## Report a vulnerability

Use **Security → Report a vulnerability** on the GitHub repository when available. If the button is missing, open a public issue titled **Request for a private security contact** with no technical details. Wait for a private channel before sharing the report.

In private, include the runDelta version or commit, operating system, Python version, expected behavior, impact and a minimal reproduction with synthetic data. Never attach credentials, private datasets or a real history database.

## Working with runDelta

- runDelta launches commands with your account's permissions. Only run commands you trust. A saved baseline can replay its original arguments when you use `compare`.
- Treat `.rundelta/` and generated reports as potentially sensitive. They can contain command arguments, output previews, file contents and metrics. `--quiet` suppresses live output while capture continues.
- Choose narrow watch paths. Inspect reports before sharing and keep local history out of version control.
- Report bugs involving unintended file access, command execution or active content in generated reports privately.
