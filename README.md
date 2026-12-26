# context-vigilance-kit

> Treat context with the same vigilance as code, and *the context becomes the parent to the code*.

**Context Vigilance** is a practice for working with AI coding agents. Every repo keeps a `context-v/` folder of living docs (specs, plans, explorations, issues, handoffs), written so that you, a future agent session, and a stranger can all pick up where the work left off. It's agent memory you can read, edit, and version like code.

This repo is the **installable kit**: a plugin (`cv`) that gives your agent the practice, workflow commands that each put it in a role, templates, and one small safety check. No database, no config, no server.

**Site:** [context-v.dev](https://context-v.dev/). Getting started, the patterns, and the changelog.

## Install

**Claude Code**, in a session:

1. Add the kit as a plugin source:
   ```
   /plugin marketplace add lossless-group/context-vigilance-kit
   ```
2. Install the plugin:
   ```
   /plugin install cv@context-vigilance-kit
   ```
3. Set up `context-v/` in your repo:
   ```
   /cv:init
   ```

No approval or listing needed; it installs straight from this repo. From a terminal, use `claude plugin marketplace add …` and `claude plugin install …`.

**Any other agent** that reads [Agent Skills](https://agentskills.io) (Codex, Cursor, OpenCode, Pi, …), in a terminal:

1. Download the kit:
   ```
   git clone https://github.com/lossless-group/context-vigilance-kit.git
   ```
2. Copy its skills into your tool's skills folder (this is the common one; check your tool's docs):
   ```
   cp -R context-vigilance-kit/agent-skills/* ~/.agents/skills/
   ```

Then ask your agent for a skill by name: *"use the init skill."*

**Anything that reads `AGENTS.md`:** paste [`starters/AGENTS.snippet.md`](starters/AGENTS.snippet.md) into your project. It points the agent at the practice, and that alone gets you most of the way.

## The cycle

Each command puts the agent in a role. In Claude Code you type them; in other tools, name the skill.

| Command | Role | What it does |
|---|---|---|
| `/cv:init` | scaffold | Creates `context-v/` and its folders, gitignores `extra/`, offers an `AGENTS.md` pointer and a `changelog/` |
| `/cv:explore "…"` | write | Starts a doc from a template, with its `type` and IDs set and a line added to its folder's `index.md`. One shortcut per kind: `/cv:spec`, `/cv:plan`, `/cv:prompt`, `/cv:blueprint`, `/cv:remind`, `/cv:issue`, `/cv:decide`, `/cv:handoff`. Or `/cv:new <kind> "…"` for any of them |
| `/cv:kickoff` | load context | Reads the latest handoff and proposes the few docs worth loading |
| `/cv:prep` | product manager | Walks an idea up the ladder (exploration → spec → plan) with acceptance criteria someone can check. Writes no code |
| `/cv:implement <plan>` | lead engineer | Builds one signed-off spec or plan, verifying each step by running it, and closes its status honestly |
| `/cv:loop <plan>` | VP of engineering | Builds a bigger one with subagents, under *your* process, written down once in `context-v/loops/` |
| `/cv:reflect` | close out | Writes the as-built state, files issues, a changelog entry, and a handoff, keeps the indexes current, checks with a fresh reader that someone could pick up what's left, then commits and pushes |
| `/cv:survey` | see the whole board | Scans every `context-v/` in a repo, or in a tree of repos, into a board, a ledger, and a map: what's in flight, stuck, stale, or finished but never closed. Reads only |
| `/cv:upgrade` | upgrade | Pulls the latest kit, however it was installed, says what changed, and offers (never forces) to bring your docs up to new conventions |

**One check runs on its own.** Before your agent writes to `context-v/`, the plugin checks that the frontmatter parses, has the folder's `type`, a title, valid dates, and well-formed, unchanged IDs. If not, the write is blocked with a message saying exactly what to fix. Everything else is judgment, and stays that way. (Needs `python3`; without it the check just doesn't run.)

## Folders, types, and the Open Knowledge Format

`/cv:init` lays down the canonical folders (`specs/`, `plans/`, `explorations/`, `issues/`, …), but they're a starting set. Create new ones when the work calls for it. Two rules keep it all readable:

- **Folder names are plural:** `research-notes/`, not `research-note/`. `extra/` (scratch, gitignored) and `sitemap/` are the long-standing singular exceptions.
- **Every doc's `type` is its folder's name** in Train-Case: `type: Specs`, `type: Explorations`, `type: Decisions`, `type: Research-Notes`.

That `type` field is the one thing the [Open Knowledge Format](https://github.com/GoogleCloudPlatform/open-knowledge-format) (OKF) requires, so a `context-v/` folder is an OKF v0.2 bundle: any OKF tool can read it. Context-v is a *profile* of OKF, adding its folders, lifecycle, versions, and IDs on top. `/cv:init` writes an OKF-shaped `context-v/index.md`, `/cv:new` sets `type` and adds each doc to its folder's index, and the frontmatter check rejects a missing or mismatched `type`. The reasoning, the status mapping, and what's still open are in [the decision](context-v/decisions/Context-V-Is-an-OKF-Profile.md); the mappings are in [`references/okf.md`](agent-skills/context-vigilance/references/okf.md). This repo's own `context-v/` passes OKF's conformance rules and renders in OKF's reference visualizer.

## Versions and ledes

Docs carry a version in `at_semantic_version`, and you choose the format:

| Format | Example | Good for |
|---|---|---|
| Semantic Versioning, `major.minor.patch` | `0.1.0` | The market standard, and what package tools expect |
| Four-part, `epoch.major.minor.patch` | `0.0.0.1` | The templates' default, with an extra number for a total pivot |
| [Epoch SemVer](https://antfu.me/posts/epoch-semver), `{epoch * 1000 + major}.minor.patch` | `1002.3.0` | Keeping an epoch inside a valid semver version |

Nothing enforces a format or asks you to migrate. Agents read all three, keep to the one a doc or repo already uses, and never convert a version. See [`references/versioning.md`](agent-skills/context-vigilance/references/versioning.md).

A doc's `lede` is plain text, not Markdown, because cards, previews, and unfurls show it raw.

## Recommended companions

Optional, installed from their own projects so they stay current. The kit's skills use them when present and never require them.

- **[Graphify](https://github.com/safishamsi/graphify):** a fast map of your codebase that `/cv:kickoff` reads first. `uv tool install graphifyy`, then `graphify install`.
- **[Archify](https://github.com/tt-a1i/archify):** diagrams checked against your repo, for specs and as-built write-ups. `npx skills add tt-a1i/archify -g`
- **[Floorplan](https://github.com/haydenschmitty/floorplan):** an interactive, plain-language map of your codebase, or a blueprint drawn from a PRD before any code exists. `claude plugin marketplace add haydenschmitty/floorplan`, then `claude plugin install floorplan@floorplan`.
- **[Chroma skills](https://github.com/chroma-core/agent-skills):** semantic search once `context-v/` outgrows folder scans. `npx skills add chroma-core/agent-skills --skill "chroma-local"`. *Disclosure: the kit's author is an investor in Chroma.*

Using a ticket system, team chat, or docs site? Copy [`starters/config.md`](starters/config.md) to `context-v/config.md` and say which tool fills each role. Without it, everything stays in `context-v/`.

## What's in this repo

```
context-vigilance-kit/
├── .claude-plugin/
│   ├── plugin.json        # the cv plugin; skills live in agent-skills/
│   └── marketplace.json   # makes this repo installable
├── agent-skills/
│   ├── context-vigilance/ # the practice: folders, frontmatter, status, templates
│   ├── pseudomonorepos/   # trees of repos, each with its own context-v/
│   ├── mobile-x-platform-w-tauri/  # wrap a hosted web app for iPhone and Android, with a non-developer owner
│   ├── init/  new/  kickoff/  prep/  implement/  loop/  reflect/
│   ├── explore/  spec/  plan/  prompt/  blueprint/  remind/  issue/  decide/  handoff/
│   └── upgrade/
├── hooks/                 # the frontmatter check (before a write) and the index check (after one)
├── starters/              # what /cv:init lays down (context-v/index.md, AGENTS.md snippet), plus config.md
├── splash/                # the site (Astro), deployed to Vercel at context-v.dev
├── context-v/             # this kit's own specs, explorations, issues, decisions
├── changelog/
├── LICENSE                # MPL-2.0
└── LICENSING.md           # what you make with the kit is yours
```

**One rule for this repo:** it's for sharing. Skills ported from our own tree are stripped of anything specific to one organization, and our tree-wide context lives in the corpus, not here. Examples can be real: the [survey examples](splash/public/examples/survey/) are views of our own tree, copied from the corpus.

## How it was designed

- **Context-v is an OKF profile (decision):** [`context-v/decisions/Context-V-Is-an-OKF-Profile.md`](context-v/decisions/Context-V-Is-an-OKF-Profile.md)
- **The plan and its decisions log:** [`context-v/explorations/Context-V-as-a-Portable-Plugin-Any-Agent-Can-Install.md`](context-v/explorations/Context-V-as-a-Portable-Plugin-Any-Agent-Can-Install.md)
- **The original MVP spec:** [`context-v/specs/MVP-to-Claude-Code-Plugin.md`](context-v/specs/MVP-to-Claude-Code-Plugin.md) (partly superseded by the exploration's decisions)
- **Making frontmatter status checkable:** [`context-v/explorations/Context-V-as-a-Claude-Code-Plugin.md`](context-v/explorations/Context-V-as-a-Claude-Code-Plugin.md)
- **The full command catalog**, including later tiers: [`context-v/specs/Commands-and-Agent-Skills-for-Context-V.md`](context-v/specs/Commands-and-Agent-Skills-for-Context-V.md)

## Related

- **[`context-v-corpus`](https://github.com/lossless-group/context-v-corpus):** The Lossless Group's own `context-v/` docs across ~40 repos, with a [public catalog](https://lossless-group.github.io/context-v-corpus/). The practice at scale. You don't need it to use the kit.
- **[`lossless-agent-skills`](https://github.com/lossless-group/lossless-agent-skills):** our org-wide skills, where `context-vigilance` and `pseudomonorepos` originate before being ported here.

## License

[MPL-2.0](LICENSE), with an additional permission: what you make with the kit is yours. Copies of its templates and starters, and the `context-v/` docs you write, carry no license obligations. See [LICENSING.md](LICENSING.md).

Branch tiers: `development` → `main` → `master`. Plugin installs and the context-v.dev deploy read `master`.
