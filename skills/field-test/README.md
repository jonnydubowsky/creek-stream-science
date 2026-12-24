# Field Test skill

Field Test is a portable research skill for people and agents. It takes an outside tool, repository, paper, video, or product link from "someone sent a link" to a judged, written, and runnable result. This repository also includes a class unit on effective research prompts, methods, skills, and practices that uses a published field test as its worked example.

## Contents

| Path | Description |
|---|---|
| [SKILL.md](SKILL.md) | The Field Test skill, with YAML frontmatter, inputs, the protocol, and guardrails |
| [curriculum/research-methods-unit/research-methods-class-unit.md](../../curriculum/research-methods-unit/research-methods-class-unit.md) | Teacher and student guide for the class unit on effective research prompts, methods, skills, and practices |
| [curriculum/research-methods-unit/aries-gis-c06-walkthrough.md](../../curriculum/research-methods-unit/aries-gis-c06-walkthrough.md) | Worked example based on [section 06 of the GIS companion field test](https://aries-gis-companion-v1.shuriq-concept-space.pages.dev/#c06) |
| [LICENSE](../../LICENSE) | MIT license for the repository |

Repository: [jonnydubowsky/creek-stream-science](https://github.com/jonnydubowsky/creek-stream-science). Class unit page: [Effective research prompts, methods, skills, and practices](https://field-test-unit-v1.shuriq-concept-space.pages.dev/).

## Quick install

Clone the repository:

```
git clone https://github.com/jonnydubowsky/creek-stream-science.git
cd creek-stream-science
```

Or download only the skill file from its raw URL:

```
curl -fsSL -o SKILL.md https://raw.githubusercontent.com/jonnydubowsky/creek-stream-science/main/skills/field-test/SKILL.md
```

### Cursor

Project skill, from a clone:

```
mkdir -p .cursor/skills/field-test
cp skills/field-test/SKILL.md .cursor/skills/field-test/SKILL.md
```

Project skill, direct download:

```
mkdir -p .cursor/skills/field-test
curl -fsSL -o .cursor/skills/field-test/SKILL.md https://raw.githubusercontent.com/jonnydubowsky/creek-stream-science/main/skills/field-test/SKILL.md
```

Personal skill, direct download:

```
mkdir -p ~/.cursor/skills/field-test
curl -fsSL -o ~/.cursor/skills/field-test/SKILL.md https://raw.githubusercontent.com/jonnydubowsky/creek-stream-science/main/skills/field-test/SKILL.md
```

### Claude Code

Personal skill, direct download:

```
mkdir -p ~/.claude/skills/field-test
curl -fsSL -o ~/.claude/skills/field-test/SKILL.md https://raw.githubusercontent.com/jonnydubowsky/creek-stream-science/main/skills/field-test/SKILL.md
```

Project skill, from a clone:

```
mkdir -p .claude/skills/field-test
cp skills/field-test/SKILL.md .claude/skills/field-test/SKILL.md
```

### Codex

```
mkdir -p ~/.agents/skills/field-test
curl -fsSL -o ~/.agents/skills/field-test/SKILL.md https://raw.githubusercontent.com/jonnydubowsky/creek-stream-science/main/skills/field-test/SKILL.md
```

### Generic agent workspace or command line

Copy the skill folder into the workspace's skills directory, or give the agent the path to the skill file and ask it to follow the file.

```
mkdir -p skills/field-test
curl -fsSL -o skills/field-test/SKILL.md https://raw.githubusercontent.com/jonnydubowsky/creek-stream-science/main/skills/field-test/SKILL.md
```

Then share a link and ask the agent to field test it.

## Protocol summary

| Step | Name | Output |
|---|---|---|
| 1 | Primary source audit | License, activity, dependencies, requirements, and linked sources, with the audit date |
| 2 | Knowledge-graph and gap analysis | A source graph, an extract graph, gaps, and research questions |
| 3 | Subsystem comparison and scored verdict | Subsystems marked exists, partial, or missing; cost, performance, and novelty scores; one verdict |
| 4 | Local runnable verification | A running demo on sample data, tests, start and stop scripts, and screenshots |
| 5 | Claim-backed educational writeup | A post in which each claim has evidence and a confidence level |
| 6 | Structured handoff | A short report with the verdict, links, open decisions, and spend |

## Verdict scale

| Verdict | Meaning |
|---|---|
| ADOPT | Use the tool as it is |
| FORK | Take the code and maintain it |
| INSPIRE | Borrow the ideas and conventions, and write any implementation from scratch |
| MONITOR | Wait and watch the tool |
| AVOID | Do not use the tool |

## Guardrails

- Make no commits, pushes, production publishes, or external messages without an explicit go-ahead.
- Make no paid sign-ups, and spend nothing over the cap without asking.
- Never print or store secrets in notes, posts, or handoffs.
- Never invent details about a missing, private, or empty source.
- Label sample or synthetic data as such, and keep it separate from real observations.
- Report a negative verdict (MONITOR or AVOID) as plainly as a positive one.

## Class unit

The class unit teaches research prompts, methods, skills, and practices. It uses [section 06 of the GIS companion field test](https://aries-gis-companion-v1.shuriq-concept-space.pages.dev/#c06), "Synthetic watershed run," as the worked example. That section reports one run of a clean-room GIS companion on a synthetic riparian watershed: 30 cells flagged as proposed canopy loss, 11 cells held for cloud or shadow, reviewer decisions on 3 patches, sediment retention estimates with uncertainty ranges, and 4 of 4 scale alignment checks passed. The unit maps each part of the page onto the Field Test protocol and ends with a lab assignment, a prompt checklist, and a verification rubric.

## License

MIT. See [`LICENSE`](../../LICENSE).
