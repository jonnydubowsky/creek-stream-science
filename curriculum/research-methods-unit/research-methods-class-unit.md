# Effective Research Prompts, Methods, Skills, and Practices

A class unit that uses section 06 of the GIS companion field test as its worked example and introduces the Field Test skill.

- Worked example: [Section 06, Synthetic watershed run](https://aries-gis-companion-v1.shuriq-concept-space.pages.dev/#c06)
- Skill file: [`skills/field-test/SKILL.md`](../../skills/field-test/SKILL.md)
- Walkthrough: [`aries-gis-c06-walkthrough.md`](aries-gis-c06-walkthrough.md)

## Learning objectives

By the end of the unit, students can:

1. Explain why an open prompt such as "summarize this tool" returns a shallow summary.
2. Write a bounded research prompt that names the source, the question, the comparison stack, the evidence required, and the output format.
3. Describe a repeatable research method as an ordered sequence of stages with an input and an output for each stage.
4. Read a `SKILL.md` file and identify the frontmatter, the inputs, the steps, and the guardrails.
5. Apply the Field Test protocol to a public tool and record a verdict with evidence.
6. Attach evidence and a confidence level to each claim, and label sample data as sample data.
7. Leave a record that another person can rerun.

## Session plan

| Session | Topic | Activity | Output |
|---|---|---|---|
| 1 | Prompts | Compare an open prompt with a bounded prompt on the same tool; read section 06 | A bounded prompt for one public tool |
| 2 | Methods | Trace the Field Test protocol through sections 01 to 10 of the example page | A stage table with inputs and outputs |
| 3 | Skills | Read `skills/field-test/SKILL.md`; install it in an agent workspace | An annotated copy of the skill |
| 4 | Practices | Check claims, evidence, confidence, data labels, spend, and guardrails in the example | A claim table with evidence |
| 5 | Lab | Run a field test on a chosen public tool | A field test report and a handoff note |

## 1. Prompts

An open prompt asks for a summary and leaves the scope, the evidence, and the output format to the model. The answer tends to restate the source description, omit the license and activity record, skip any comparison, and give no way to check the result.

A bounded research prompt states:

- **Source:** the exact URL or document to read.
- **Question:** the decision the research supports, such as whether to use the tool.
- **Comparison stack:** the systems the tool is compared against.
- **Evidence:** what counts as support, such as the README, the license, the commit log, or a test run.
- **Checks:** the conditions the result must meet.
- **Output:** the verdict scale, the claim table, and the record to leave behind.
- **Limits:** the spend cap, the data allowed, and what to do when the source is missing.

### Open prompt and bounded prompt

Open prompt:

```
Summarize this tool: <repository URL>
```

Bounded prompt:

```
Field test <repository URL>.
Read the README, license, commit log, and linked papers, and record the audit date.
Compare each subsystem with <comparison stack> and mark it exists, partial, or missing.
Score cost, performance, and novelty, and give one verdict: ADOPT, FORK, INSPIRE, MONITOR, or AVOID.
Run the tool locally on sample data and record the test results.
List each claim with its evidence and a confidence level.
Stay at $0 spend, and stop and say so if the source is missing.
```

### Student prompt checklist

| Item | Check |
|---|---|
| Source | The prompt names the exact source URL or document |
| Question | The prompt names the decision the research supports |
| Comparison | The prompt names what the source is compared against |
| Evidence | The prompt says what counts as evidence |
| Checks | The prompt states the conditions the result must meet |
| Output | The prompt names the verdict scale and the output format |
| Provenance | The prompt asks for sources, dates, and evidence for each claim |
| Limits | The prompt sets the spend cap, the allowed data, and the rule for a missing source |
| Reproduction | The prompt asks for commands, files, or data that let another person rerun the work |

## 2. Methods

A research method is a repeatable sequence of stages. Each stage takes defined inputs and produces a recorded output that the next stage uses. The Field Test protocol is one such method, written for deciding whether an outside tool is worth using.

| Stage | Input | Output |
|---|---|---|
| Primary source audit | Source URL | Audit table: license, activity, dependencies, requirements |
| Knowledge-graph and gap analysis | Audited source text | Source graph, extract graph, gaps, research questions |
| Subsystem comparison and verdict | Subsystem chart and comparison stack | Comparison table, scores, one verdict, borrow and skip list |
| Local runnable verification | Tool or clean-room reimplementation | Running demo, tests, outputs, screenshots |
| Claim-backed educational writeup | Verdict, demo, evidence | Post with claim metadata |
| Structured handoff | All outputs | Short report with verdict, links, open decisions, spend |

## 3. Skills

A skill is a portable specification of a method, written as a `SKILL.md` file that a person or an agent can follow. The file starts with YAML frontmatter that gives the skill a `name` and a `description`. An agent reads the description to decide when to load the skill, then follows the steps and guardrails in the body.

Structure of the Field Test skill:

```
---
name: field-test
description: >-
  Use when someone shares a tool, repository, paper, video, or product link ...
license: MIT
---

# Field Test
## Inputs to settle first
## Protocol
### Step 1. Primary source audit
### Step 2. Knowledge-graph and gap analysis
### Step 3. Subsystem comparison and scored verdict
### Step 4. Local runnable verification
### Step 5. Claim-backed educational writeup
### Step 6. Structured handoff
## Guardrails
```

### Verdict scale

| Verdict | Meaning |
|---|---|
| ADOPT | Use the tool as it is |
| FORK | Take the code and maintain it |
| INSPIRE | Borrow the ideas and conventions, and write any implementation from scratch |
| MONITOR | Wait and watch the tool |
| AVOID | Do not use the tool |

## 4. Practices

- **Provenance:** record where each finding came from, when the source was checked, and who confirmed a claim.
- **Claim metadata:** give each claim an identifier, its evidence, and a confidence level.
- **Data labels:** label synthetic or sample data, and keep it separate from real observations.
- **Spend and safety guardrails:** default to free and local tools, stay under the spend cap, never print secrets, and make no commits, pushes, or external messages without approval.
- **Negative verdicts:** report MONITOR or AVOID as plainly as ADOPT.
- **Runnable local proof:** leave commands, data, tests, and outputs that another person can rerun.

## 5. Worked example: section 06

Section 06 of the example page reports one run of a clean-room GIS companion on a synthetic riparian watershed: a 20 by 30 grid of 20 m cells across upper, middle, and lower sub-basins, with a baseline in summer 2019 and a follow-up in summer 2025.

- The run flags 30 cells as proposed canopy loss and holds 11 cloudy or shadowed cells.
- Reviewers confirmed 2 patches: the middle sub-basin riparian clearing (0.48 ha, confirmed after a classroom field walk) and the lower sub-basin upland clearing (0.60 ha). The upper sub-basin patch (0.12 ha) is held for a revisit.
- The sediment retention model slot reports a retention change of -0.317 t/yr for the middle sub-basin and -0.238 t/yr for the upper sub-basin, with uncertainty ranges, and marks each estimate as model proposed.
- All 4 scale alignment checks (CRS, spatial resolution, temporal window, units) passed.

The full walkthrough, with every table and the mapping onto the Field Test protocol, is in [`aries-gis-c06-walkthrough.md`](aries-gis-c06-walkthrough.md).

## 6. Lab assignment

**Task.** Choose one public tool, repository, or paper. Run a Field Test on it and submit a report.

**Steps**

1. Write a bounded prompt using the prompt checklist.
2. Audit the primary source and record the audit date.
3. Build or sketch a source summary and an extract summary, and list at least two gaps or research questions.
4. Compare subsystems with a stack you know, mark each exists, partial, or missing, and give one verdict with scores.
5. Run the tool locally on sample data, or explain why it cannot run, and record the result.
6. Write a claim table with evidence and confidence for each claim.
7. Write a handoff note of six lines or fewer.

**Submit**

- The bounded prompt.
- The audit table.
- The comparison table and verdict.
- The verification record (commands, test results, screenshots).
- The claim table.
- The handoff note.

## 7. Verification rubric

| Criterion | Meets the criterion | Partly meets | Does not meet |
|---|---|---|---|
| Bounded prompt | Names source, question, comparison, evidence, checks, output, and limits | Names source and question, and misses two or more other items | Open prompt with no bounds |
| Source audit | Records license, activity, dependencies, and audit date from the primary source | Records some audit items | Restates the source description |
| Comparison and verdict | Marks each subsystem, scores cost, performance, and novelty, and gives one verdict with reasons | Gives a verdict with partial comparison | Gives an opinion with no comparison |
| Runnable verification | Runs the tool or reimplementation and records commands and test results | Describes how it would run | No verification record |
| Claim metadata | Every claim has evidence and a confidence level | Some claims have evidence | Claims have no evidence |
| Provenance and limits | Labels sample data, records sources and dates, and states limits | Labels some data and sources | Mixes sample data with real observations or omits limits |
| Guardrails | Stays within the spend cap, exposes no secrets, and makes no unapproved publish | Breaks one guardrail with a note | Breaks a guardrail with no note |
| Reproducible record | Another person can rerun the work from the submitted commands, data, and files | Record is incomplete | No record |

## 8. Download and installation

The skill is published on GitHub in [jonnydubowsky/creek-stream-science](https://github.com/jonnydubowsky/creek-stream-science), with install notes in [skills/field-test/README.md](../../skills/field-test/README.md).

```
git clone https://github.com/jonnydubowsky/creek-stream-science.git
cd creek-stream-science
```

Cursor, project skill:

```
mkdir -p .cursor/skills/field-test
cp skills/field-test/SKILL.md .cursor/skills/field-test/SKILL.md
```

Claude Code, personal skill:

```
mkdir -p ~/.claude/skills/field-test
cp skills/field-test/SKILL.md ~/.claude/skills/field-test/SKILL.md
```

Codex, project skill:

```
mkdir -p .agents/skills/field-test
cp skills/field-test/SKILL.md .agents/skills/field-test/SKILL.md
```

Generic agent workspace:

```
mkdir -p skills/field-test
```

Then ask the agent to field test a link.

## License

MIT. See [`LICENSE`](../../LICENSE).
