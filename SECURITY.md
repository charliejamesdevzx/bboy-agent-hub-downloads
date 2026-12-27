# Security

Report a problem privately through **Security → Report a vulnerability** on GitHub. Please do not open a public issue.

## What Agent Hub protects

- **Credentials.** It never reads the credentials of an agent or of GitHub. The only ones it stores are those you enter for MCP servers, in the macOS keychain, or on Linux in the password store of your desktop. They are never shown again, and are not in its database or the settings of the agents. Known credential formats are removed from activity entries and session titles. Detection is by pattern, so an unusual secret can get through.
- **Agent safeguards.** Modes that switch off an agent's own permission checks are not offered.
- **Commands.** Programs are started with separate arguments, never through a shell. A task cannot turn into an option. A project's commands run only when you press Run, or start a workflow that lists them.
- **The task queue** is off until you start it, and after every restart. A task runs once, with a time limit, and only you can repeat it. Agents in it may edit their worktree. Anything else they would ask about is refused.
- **App lock.** Your system recognises you (on Linux through polkit), and the app only learns yes or no. While it is locked, the engine refuses every request, and notifications do not say what they are about. Agents go on working.
- **Your work.** A worktree with uncommitted changes, or with commits on no branch, cannot be removed. Ignored files that would be lost are named first. Pushing asks first and never overwrites the remote.
- **Workflows.** They start only after you agree to a summary of what will run. Planners and reviewers get read-only permissions, and changes they make anyway are undone. Rounds and time are always limited. A limit, failure or restart stops the run until you decide. Nothing is committed, merged or pushed.
- **MCP servers.** A server you add runs in a sandbox unless you switch that off. It cannot read your home folder, apart from installed programs and folders you allow. It writes only in its own folder and those. It cannot open apps, start background jobs, stop other programs, see their variables and settings, or use a terminal. You can also cut it off from the network, which includes looking up names. Entries that others made are never changed.
- **GitHub.** Creating, reviewing and merging ask first, and say who will see it. A pull request is merged only as you saw it, and never with failed or running checks, conflicts or unmet rules. An issue given to an agent is marked as written by somebody else, with a mark the author cannot guess.
- **Skills** are copied only after you agree, never over an existing one, and not if they contain links.
- **Untrusted repositories.** Viewing status and diffs, and the checkpoints of workflows, do not start hooks, filters or other programs a repository or its submodules configure. Changes inside a submodule are therefore not shown. Diffs of files outside the repository are refused.
- **The interface.** It has no access to files or programs, except through checked engine methods. Outside content is not loaded.
- **Data.** The data folder is readable only by you (0700). On Windows it is as private as your user folder, where it is by default.

## What it does not protect

- **Agents are not sandboxed by Agent Hub.** They run with your permissions, within the limits the agent itself sets. A worktree separates changes, it is not a security boundary.
- **MCP servers can misuse what you give them.** A server knows its credentials, and with the network it can send away anything it sees. Text in its answers can mislead an agent. The sandbox does not cover files outside your home folder that every program can read, or servers set up elsewhere.
- Any program that runs as you can ask the keychain, or an unlocked password store on Linux, for the credentials of MCP servers. The launchers need this, because agents start them without Agent Hub.
- On macOS the sandbox uses `sandbox-exec`, which Apple calls deprecated and still ships.
- On Linux it uses bubblewrap. A restricted server sees only the programs and settings of the system, installed programs, its own folder and the ones you allow. It has a space of its own for processes and temporary files, and can make no sockets except those of the network. The kernel is shared, so a fault in the kernel could open it. Some systems forbid such sandboxes. The app tries it, and refuses to restrict a server rather than only seeming to. See [the troubleshooting guide](docs/troubleshooting.md).
- On Linux the lock and the credentials need parts of the desktop that may be missing. Settings and the MCP page then say which.
- On Windows, the app lock, stored credentials and MCP servers on your computer do not exist yet. The app refuses them and says so.
- **The app lock is a curtain, not a safe.** It keeps people at your computer out of the app. Somebody who can use your account can read the files directly.
- **The checks of a workflow run code that agents wrote**, with your permissions and without asking for each command. Use workflows only in projects you trust. Claude Code also skips its trust question in this mode.
- Text in a repository can mislead an agent that reads it, a reviewer too. A passed review is no proof. Look at the changes before you approve them.
- A checkpoint holds every file Git does not ignore. A secret in such a file stays in your local repository until you remove the workflow and Git cleans up.
- A token limit is checked against the agents' logs every 5 seconds, so it can be exceeded.
- Claude Code sessions get a setting that lets Claude Code report requests and limits to Agent Hub. It is a small script in `~/.bboy-agent-hub/signals`, and applies to that session only.
- A commit runs the Git hooks of the repository, as in a terminal.
- The database is not encrypted. It holds names and paths of projects, session titles, token counts, and the goals, plans, reviews and check output of workflows. Credentials are not removed from those.
- The app is not notarized, so macOS warns about copies that were downloaded.
