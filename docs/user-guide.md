# User guide

## Start

1. **Projects → Add project**, and choose the folder of one project.
2. **New session** (⌘J). Choose an agent, and write a task if you like.
3. Leave **Work in a separate worktree** on when agents should not touch each other's files or yours. The copy starts from the last commit, so uncommitted changes are not in it.

| Keys | Action |
|---|---|
| ⌘J | New session |
| ⌘K | Commands: pages, projects and sessions |
| ⌘1 to ⌘9 | Pages |

On Linux and Windows, use Ctrl and Shift in place of ⌘. Ctrl Shift C and Ctrl Shift V copy and paste in a terminal.

## Sessions

Sessions keep running while you use other pages or close a pane. Closing the window asks first, then stops them. **Pause** halts the processes, and a long pause can break an agent's connection.

**Resume** continues a Claude Code or Codex conversation in the same folder. For Codex it is missing when Agent Hub could not tell which conversation belongs to the session. Use `codex resume` in a terminal then.

A session that needs an answer shows **Needs you**, and is listed on the **Overview**. While Agent Hub is in the background you also get a notification. macOS asks once whether to allow them. Switch them off in **Settings**.

## Tasks

Queue work that agents can do alone.

1. **Tasks → Add task.** Write everything that matters, because nobody can answer questions. Only Claude Code and Codex can do this.
2. Choose **After** another task to build on its result. It goes on in the same worktree. Other tasks get their own.
3. **Start queue**, and agree. It uses your plan or quota. Tasks you add while it runs start too.

When it is done, read the report, look at **Changes**, and commit what you like. A task that failed or reached its time limit is not repeated by itself. **Try again** goes on with the files as they are.

## Workflows

A workflow lets agents take turns on one goal: a planner, an implementer, your checks, and a reviewer. When a check fails or the reviewer asks for changes, the implementer gets another round.

1. **Workflows → New workflow.** Write the goal, and choose who does what. Planner and reviewer can be left out.
2. **Checks** decide whether the work is good, so name real ones, such as your tests. A new worktree has no installed packages. **Prepare the worktree** is where they are installed.
3. Read what will run, and agree. No agent runs before that.

It stops and waits for you when a plan or result needs approval, a limit is reached, a step fails, a review is unclear, or the app was closed. Then you can:

| Choice | Effect |
|---|---|
| Approve, Continue, Allow more | Goes on. An unfinished step is repeated |
| Send instructions | The next step follows what you wrote. After the first build this is a new round |
| Accept as it is | Completes it, marked as not verified |
| Go back to here | Sets the files back to a checkpoint. The files as they were are saved first |
| End workflow | Stops for good. The worktree stays |

Nothing is committed for you. Take the work over as below.

![A finished workflow, shown with the test agents](images/workflow.png)

## Take over an agent's work

On **Git**, choose the project and the worktree. Review, stage and commit. Then merge the `hub/…` branch in your project, or open a pull request on the **GitHub** page. When it is merged, remove the worktree. Its branch stays.

![Two agents side by side, shown with the test agents](images/terminals.png)

## GitHub

Install [`gh`](https://cli.github.com) and run `gh auth login` once. The page then shows open pull requests, issues and the last checks of the project.

![The GitHub page, with test data](images/github.png)

- **New pull request** takes a branch of the project or of a worktree. Push it first, there is a button for that.
- **Merge** is off while a check fails or runs, or GitHub has another objection. The line above it says which. Agent Hub has no way around it.
- **Your review** below the changes sends a comment, an approval or a request for changes in your name. GitHub does not let you approve your own pull request.
- **Give to an agent** puts an issue into a new session. Read it before you start: anyone may have written it.

## MCP servers

MCP servers give agents more tools. On **MCP**, add one with the command from its documentation, for example `npx -y @modelcontextprotocol/server-memory`.

1. Put keys and passwords in **Variables**, not in the command.
2. Keep **Restrict this server** on, and allow only the folders it needs.
3. **Check** starts it once and lists its tools. The first time can take a while, because packages are downloaded.
4. Tick the agents that should use it. They see it in new sessions, in every project.

A server on the web signs in through the agent: `/mcp` in Claude Code, `codex mcp login <name>` for Codex. Agents start the servers from `~/.bboy-agent-hub`, also when Agent Hub is closed, so do not move that folder.

## Prompts and skills

**Library** keeps prompts you use often. `{{file}}` in a prompt becomes a field to fill in. Choose one under **Saved prompt** when you start a session or workflow.

Skills are instructions that agents pick up by themselves. The list shows those in the folders of Claude Code and Codex and in your projects. **Copy to** gives a copy to the other agent. Later changes to one do not reach the other.

## BBOY DevStack

If you use DevStack, **Projects** shows the address and versions of each project it runs, and offers to add the others. Start and stop sites in DevStack itself.

## What the usage numbers mean

| Number | Source |
|---|---|
| New tokens | Counted: input, cache writes and output in the logs on this computer |
| Read from cache | Counted: input that was sent again, usually billed far lower |
| Claude Code at API prices | Estimated by Claude Code. It is not your subscription bill. A session counts in full if it was active in the period |
| Codex limits | Reported by Codex the last time you used it, with that time |
| Claude Code limits | Reported by Claude Code during sessions in Agent Hub, with a Claude subscription. Missing if you have a status line of your own: use `/usage` in a session then |
| Your token limits | Set by you in **Settings**. They warn, and do not stop agents |
| Estimate at the same pace | Calculated: tokens so far, continued to the end of the week or month. A week starts on Monday |

## App lock

**Settings → App lock** locks Agent Hub after some minutes without mouse or keyboard, and when it opens. macOS asks for Touch ID or your password. **Commands → Lock Agent Hub** (⌘K) locks at once. Text in an open form is lost then. Agents go on working.

## Backups

One a day in `~/.bboy-agent-hub/backups`, the last 7 are kept. To restore one, quit the app, move `hub.sqlite`, `hub.sqlite-wal` and `hub.sqlite-shm` away, and copy the backup to `hub.sqlite`.
