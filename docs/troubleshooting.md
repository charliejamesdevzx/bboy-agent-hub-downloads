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
| A worktree cannot be removed | Commit or discard its changes, put its commits on a branch, and stop sessions in it. A task in the queue can need it too |
| "Git repository of its own" in a workflow | An agent or installer made a repository inside the worktree. Delete its `.git` folder, or ignore the folder, and continue |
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

## Servers cannot be restricted on Ubuntu

Ubuntu 24.04 does not let bubblewrap make sandboxes until it has a profile for it. Ubuntu has one, but does not switch it on. This does, for every program that uses bubblewrap:

```bash
sudo apt install apparmor-profiles
sudo ln -s /usr/share/apparmor/extra-profiles/bwrap-userns-restrict /etc/apparmor.d/
sudo apparmor_parser -r /etc/apparmor.d/bwrap-userns-restrict
```

Agent Hub does not do this by itself, because it changes the security settings of your computer. No restart is needed.
