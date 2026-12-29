# BBOY Agent Hub

One workspace for Claude Code, Codex and other command line agents, on your own computer. Free, with no account and no server.

**[Website and downloads: agents.bboy.agency](https://agents.bboy.agency)** · [All versions and files](https://github.com/charliejamesdevzx/bboy-agent-hub-downloads/releases)

**This is a beta.** Agents run with your permissions, so commit your work first, and read [what the app does not protect](SECURITY.md#what-it-does-not-protect).

![Two agents side by side, shown with test agents](docs/images/terminals.png)

## What it does

- Runs several agents and terminals side by side, each in its own Git worktree if you like
- Queues tasks that agents do without you, with a time limit
- Lets agents plan, build and review in rounds, with your checks and your approval
- Shows token use, counted from the logs on your computer
- Shows changes, pull requests and issues. Nothing is pushed or merged unless you do it
- Adds MCP servers to Claude Code and Codex, in a sandbox on Mac and Linux

The agents are not included. Install and sign in to them yourself. They use your own plan or quota.

## Which file

| Your computer | File |
|---|---|
| Mac, Apple Silicon or Intel, macOS 13 or later | `macOS_universal.dmg` |
| Windows 10 (1809 or newer) or 11, Intel or AMD | `Windows_x64-setup.exe` |
| Ubuntu 22.04, Debian 13 or newer, Intel or AMD | `Linux_amd64.deb` |
| The same on ARM | `Linux_arm64.deb` |
| Fedora 45 or newer, Intel or AMD | `Linux_x86_64.rpm` |
| The same on ARM | `Linux_aarch64.rpm` |

You also need [Git](https://git-scm.com/downloads).

## Install

### Check the download first

Download the installer and `SHA256SUMS.txt` from the [same release](https://github.com/charliejamesdevzx/bboy-agent-hub-downloads/releases/tag/v0.1.0-beta.1). The examples below use beta 1. From your downloads folder, run the command for your system, replacing the filename if you chose a different package.

| System | Command |
|---|---|
| macOS | `shasum -a 256 BBOY-Agent-Hub_0.1.0_macOS_universal.dmg` |
| Windows PowerShell | `Get-FileHash -Algorithm SHA256 BBOY-Agent-Hub_0.1.0_Windows_x64-setup.exe` |
| Linux | `sha256sum BBOY-Agent-Hub_0.1.0_Linux_amd64.deb` |

Find the exact filename in `SHA256SUMS.txt` and compare all 64 hexadecimal characters, ignoring letter case. If the entry is missing or differs, stop and check the release and architecture before downloading again. A match verifies consistency with the published file list. The installers are unsigned, so it cannot establish publisher identity.

### Optional automatic comparison

If you have Python 3.8 or newer, you can skip the manual comparison. Save [verify_download.py](tools/verify_download.py) as a raw file next to the installer and `SHA256SUMS.txt`. Review the script before running it. From that folder, use the original installer name for your platform.

| System | Command |
|---|---|
| macOS | `python3 -I verify_download.py BBOY-Agent-Hub_0.1.0_macOS_universal.dmg` |
| Windows PowerShell | `py -3 -I verify_download.py BBOY-Agent-Hub_0.1.0_Windows_x64-setup.exe` |
| Linux | `python3 -I verify_download.py BBOY-Agent-Hub_0.1.0_Linux_amd64.deb` |

The script works offline and checks only the named file. It never runs the installer. **Match** means the file agrees with the list, which still does not authenticate the publisher. For any other result, stop and check both filenames and the release before trying again.

### Install the verified package

**Mac.** Open the `.dmg` and drag the app to Applications. It is not signed with an Apple Developer ID, so macOS refuses to open it the first time. If you trust this file, allow it in System Settings → Privacy & Security → **Open Anyway**.

**Windows.** Install [Git for Windows](https://git-scm.com/download/win), then run the installer. It is not signed, so Windows will probably warn that it does not know the publisher. **More info → Run anyway** goes on, if you trust this file. No protection needs to be switched off.

**Linux.** Use the full name of the file:

```bash
sudo apt install ./BBOY-Agent-Hub_0.1.0_Linux_amd64.deb
```

```bash
sudo dnf install ./BBOY-Agent-Hub_0.1.0_Linux_x86_64.rpm
```

**Update:** quit the app and install the new version over it. Your data is kept.

**Remove:** delete the app, uninstall it in the settings of Windows, or remove the package `bboy-agent-hub` on Linux. Your data stays in `.bboy-agent-hub` in your home folder. Work of agents that was not committed is in there too, so look before you delete it.

## Known limits

- **Windows** is new and was tried on one real computer. The app lock, stored credentials, MCP servers that run on the computer, pausing, and the questions and limits of Claude Code are missing there.
- **Linux** was tested in containers only, not on a real computer. The `.rpm` for Intel and AMD was built, but not installed in a test.
- **Intel Macs:** tested on Apple Silicon with Rosetta only.
- **Agents:** a workflow and three queued tasks ran with the real Codex. Workflows have not run with the real Claude Code. Gemini CLI, OpenCode, Aider and Ollama are found, but starting them was not tested.
- The app does not update itself.

## Help

[Contributing](CONTRIBUTING.md) · [User guide](docs/user-guide.md) · [Troubleshooting](docs/troubleshooting.md) · [Security](SECURITY.md)

Something is wrong? [Open an issue](https://github.com/charliejamesdevzx/bboy-agent-hub-downloads/issues) with your system, what you did and what you saw. Everyone can read it, so leave out anything private. Report security problems [privately](https://github.com/charliejamesdevzx/bboy-agent-hub-downloads/security/advisories/new).

This repository holds the installers and guides. The source code is not here. The app is under the [MIT licence](LICENSE), and contains [software of others](THIRD-PARTY-LICENSES.txt).

Made by Charlie James Z. Abejo, [BBOY Agency](https://bboy.agency).
