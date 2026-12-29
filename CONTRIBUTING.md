# Helping with Agent Hub

This repository hosts releases and guides. For a documentation correction, edit the relevant Markdown file and open a pull request. Include the release, platform and steps you checked. Mark any steps you could not test. Keep installer binaries out of pull requests.

## Test the download checker

Run `python3 -I -B -m unittest discover -s tests -v` from the repository root. On Windows, replace `python3` with `py -3`. Tests use temporary files and the Python standard library. No installers are needed.

Keep the check offline and retain the exit codes for automation. A match returns `0`, a digest mismatch returns `1`, and missing files, invalid lists or usage errors return `2`.

## Report a problem

For a possible vulnerability, follow [the private reporting instructions](SECURITY.md). For other problems, search [existing issues](https://github.com/charliejamesdevzx/bboy-agent-hub-downloads/issues) first. Include these details in a new report or a relevant existing thread.

- Agent Hub version, installer filename, OS version and processor architecture
- Minimal steps using a disposable project with no client data
- Expected and actual results, including any short, redacted error message
- Whether the issue happens every time and the last version that worked, if known

Before posting, remove tokens, account names, local paths, private repository URLs and prompts. Avoid raw logs and full desktop captures. When an image helps, crop it to the relevant controls and describe what it shows in text.
