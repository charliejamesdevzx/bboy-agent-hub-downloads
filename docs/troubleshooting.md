# Troubleshooting

| Problem | What to do |
|---|---|
| An agent is not found | Check that `which <agent>` works in a new terminal window, then restart the app and choose **Check again** |
| "Version unknown" | The reason is on the **Logs** page |
| "Already open" | Another copy uses the same data. Quit it first |
| Claude Code is not signed in | Start a session and use `/login` |
| An MCP server does not start | Choose **Check** on the MCP page. The message shows what the server said. If it cannot read or write something, allow its folder |
| An MCP server fails after an update of Node.js or Python | Choose **Check** once. This writes its launcher again, with the new location |
| GitHub is not signed in | Run `gh auth login` in a terminal, then **Refresh** |
| No separate worktree offered | The project needs Git and at least one commit |
| A worktree cannot be removed | Stop sessions and check queued tasks. Save local changes, including any files you need that Git ignores. Keep commits on a branch and [check for nested repositories](#check-for-nested-repositories) before removal |
| "Git repository of its own" in a workflow | Pause the workflow and [identify the nested repository](#check-for-nested-repositories). Keep its `.git` intact |
| "A filter of its own" when starting a workflow | The repository uses a program such as git-crypt to change files. Workflows do not work there. Sessions and tasks do |
| A task cannot start | The task before it failed or was removed. Try that one again, or remove this one |
| No notifications | Allow them in System Settings, Notifications. They only appear while Agent Hub is in the background |
| "This system does not let bubblewrap restrict servers" | See [below](#servers-cannot-be-restricted-on-ubuntu). In a container, the sandbox needs rights that containers usually do not have |
| "The password store of your desktop did not answer" | Start and unlock GNOME Keyring, KWallet or another program that offers the Secret Service |
| "Your desktop shows no question for a password" | Start a polkit agent. Most desktops do this. Small window managers need one of their own, such as `lxpolkit` |
| The window stays empty on Linux | Start it with `WEBKIT_DISABLE_DMABUF_RENDERER=1 bboy-agent-hub`. Some graphics drivers need this |
| Usage looks too low | Only logs on this computer count, and agents delete old logs |
| "The database is damaged" | [Restore a backup](user-guide.md#backups) |
| macOS says the app cannot be checked | The app is not notarized. If you trust the file, allow it in System Settings, Privacy & Security |

## Check for nested repositories

A folder inside your project can have its own Git history. A commit in the outer project does not save changes inside that repository. Removing the inner `.git` directory can lose local commits and stashes. In a submodule or linked worktree, [`.git` may be a file pointing elsewhere](https://git-scm.com/docs/gitrepository-layout).

From the folder named in the warning, run these checks in a project you trust. They do not remove files or change branches.

```sh
git rev-parse --show-toplevel
git rev-parse --show-superproject-working-tree
git worktree list
git status --short --branch
```

- If the first command names the outer project, check that you opened the right folder. Stop if Git reports an error.
- If the second command prints a path, the folder belongs to a submodule. Save its work separately and follow the project's submodule instructions.
- If the folder appears as an additional checkout in `git worktree list`, manage it from the repository that owns it. Leave the link in place.
- For an independent repository, preserve its history and local files outside the outer worktree before any cleanup. If a setup step created it, change that step to use a separate location and retry in a fresh worktree.

If the nested checkout is intentional, leave the workflow paused until you know how the project handles it. Ignoring the folder does not back it up.

## Servers cannot be restricted on Ubuntu

Ubuntu 24.04 does not let bubblewrap make sandboxes until it has a profile for it. Ubuntu has one, but does not switch it on. This does, for every program that uses bubblewrap:

```bash
sudo apt install apparmor-profiles
sudo ln -s /usr/share/apparmor/extra-profiles/bwrap-userns-restrict /etc/apparmor.d/
sudo apparmor_parser -r /etc/apparmor.d/bwrap-userns-restrict
```

Agent Hub does not do this by itself, because it changes the security settings of your computer. No restart is needed.
