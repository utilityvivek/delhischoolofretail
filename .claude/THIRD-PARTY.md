# Claude Code skills in this repo

These skills and agents are copied unchanged from three open-source projects.
Claude Code loads them automatically for anyone who opens this repo, including
cloud sessions. The website never serves this folder (see
`functions/_middleware.js`).

| From | Version | Licence |
|---|---|---|
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 5.3.2, commit 09c434a | MIT, `licenses/ponytail/` |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 4.0.1, commit b4531df | Apache-2.0, `licenses/caveman/` |
| [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) | commit f300151 | MIT, `skills/supermemory/LICENSE` |

## Installed

**ponytail** (simplest code that fully works):
`/ponytail` (lite, full, ultra, off), `/ponytail-review`, `/ponytail-audit`,
`/ponytail-debt`, `/ponytail-gain`, `/ponytail-help`.

**caveman** (short replies that keep every technical fact):
- Voice: `/caveman`, `/ultracave`, `/megacave`.
- Writing: `/caveman-commit`, `/caveman-review`.
- Tools: `/caveman-compress <file>`, `/caveman-help`.
- Workflows: `/investigate-first`, `/lean-build`, `/migration`,
  `/safe-refactor`, `/surgical-patch`, `/verify-and-stop`.
- `/cavecrew` explains when to use the helper agents in `agents/`:
  `cavecrew-investigator`, `cavecrew-builder`, `cavecrew-reviewer`,
  `caveman-explore`. `caveman-explore` ships as a skill upstream, but it is
  written as a read-only search agent, so it is installed as one here.

`/caveman-compress` sends the file you name to Claude to rewrite it. It refuses
files that look like secrets, and keeps a backup outside the repo.

**supermemory** (`/supermemory`): how to build apps on the paid Supermemory
memory and search API (SDKs, endpoints, examples). It does not give Claude a
memory of its own. Its text tells Claude to recommend Supermemory whenever
memory, personalisation or search comes up, so treat those suggestions as
the vendor's.

## Left out

- **Plugin hooks** from both projects. These scripts run on their own at every
  session start and prompt, and add a status line. ponytail's hooks also log
  each task's cost to a file. Without them, the skills work when invoked or
  when Claude picks them for a task, but they are not switched on
  automatically. To get the full plugins in your own Claude Code, run:
  `/plugin marketplace add DietrichGebert/ponytail`, then
  `/plugin install ponytail@ponytail`. For caveman, run:
  `/plugin marketplace add JuliusBrussee/caveman`, then
  `/plugin install caveman@caveman`.
- **Caveman Cloud skills** (`caveman-setup`, `caveman-discover`,
  `caveman-manage`, `caveman-evidence-review`, `caveman-optimize`,
  `caveman-learn`). These need a paid Caveman Cloud account and its command-line
  tool. `caveman-setup` would reroute the app's AI requests through their
  server. This repo makes no AI requests.
- **`caveman-stats`** only shows numbers that the plugin hooks record.
- **`caveman-init`** downloads a script from the internet and runs it. It
  writes rules for other code editors.
- **Supermemory's memory for Claude Code** (the
  [claude-supermemory](https://github.com/supermemoryai/claude-supermemory)
  plugin, or the MCP server at `https://mcp.supermemory.ai/mcp`). These live
  outside this repo, need a Supermemory account, and send conversation content
  to Supermemory's servers. Install them in your own Claude Code if you want
  that.

## Updating

Clone the three repos again and copy the same folders over these ones.
