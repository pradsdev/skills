# skills

## Attribution

This collection contains adaptations of Matt Pocock’s MIT-licensed skills. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for source mappings and preserved notices. Each adapted skill bundles its own license and attribution files for individual installation.


A personal collection of [Claude Code](https://claude.com/claude-code) skills for an idea-to-shipped-code engineering workflow: sharpening a rough idea into a spec, breaking it into tickets, implementing, reviewing, and keeping the codebase's domain language and architecture honest along the way.

## Getting started

Run `/setup-repo-skills` once in a new repo before using any of the others — it configures the GitHub issue tracker, triage label vocabulary, and domain-doc layout the rest of these skills assume.

Not sure which skill fits your situation? Run `/boss` — it's a router over everything below.

## Skills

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
