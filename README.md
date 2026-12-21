# skills

## Seat Scout (India)

You pick the movie. Seat Scout helps you find your seats. A Hermes skill for movie showtimes and exact-seat checks through District MCP, for supported cinemas in India. Read the [Seat Scout guide](movie-seat-watcher/README.md) for connection requirements, examples, and optional finite monitoring.

```bash
hermes skills install pradsdev/skills/movie-seat-watcher
```

Or install only this skill with the open Skills CLI:

```bash
npx skills add pradsdev/skills --skill movie-seat-watcher --agent hermes-agent
```

Installing Seat Scout does not install the engineering workflow or configure District. Each recipient needs their own supported connection.

## Attribution

This collection contains adaptations of Matt Pocock’s MIT-licensed skills. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for source mappings and preserved notices. Each adapted skill bundles its own license and attribution files for individual installation.


## Engineering skills

A personal collection of [Claude Code](https://claude.com/claude-code) skills for an idea-to-shipped-code engineering workflow: sharpening a rough idea into a spec, breaking it into tickets, implementing, reviewing, and keeping the codebase's domain language and architecture honest along the way.

## Getting started

For the engineering workflow only, run `/setup-repo-skills` once in a new repo before using the other engineering skills — it configures the GitHub issue tracker, triage label vocabulary, and domain-doc layout the rest of these skills assume.

Not sure which skill fits your situation? Run `/boss` — it's a router over everything below.

## Engineering skill list

| Skill | What it does |
| --- | --- |
| `/boss` | Router — ask which skill or flow fits your situation. |
| `/setup-repo-skills` | Configure a repo's issue tracker, triage labels, and domain doc layout. Run once, first. |
| `/grill-with-docs` | Relentless interview to sharpen a plan or design, capturing glossary terms and ADRs as it goes. |
| `/domain-modeling` | Build and sharpen a project's domain model — terminology, ubiquitous language, ADRs. |
| `/to-spec` | Turn the current conversation into a spec and publish it to the issue tracker. |
| `/to-tickets` | Break a plan or spec into tracer-bullet tickets with declared blocking edges. |
| `/implement` | Implement a piece of work from a spec or set of tickets. |
| `/code-review` | Review a diff along two axes — coding standards and spec conformance — via parallel sub-agent reviews. |
| `/triage` | Move incoming issues and external PRs through a triage-role state machine into agent-ready briefs. |
| `/diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions — tight feedback loop, then a regression test. |
| `/wayfinder` | Plan work too big for one session as a shared map of decision tickets, resolved one at a time. |

## Layout

Each skill is a folder containing a `SKILL.md` (the skill's instructions, with `name`/`description` frontmatter) plus any supporting templates it needs.
