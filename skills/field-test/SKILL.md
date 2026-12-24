---
name: field-test
description: >-
  Use when someone shares a tool, repository, paper, video, or product link
  (often bare, or with "do the same" or "field test this") and wants to know
  whether it is worth using. The skill audits the primary sources, builds
  knowledge graphs and gap analysis, compares subsystems and scores a verdict
  (ADOPT, FORK, INSPIRE, MONITOR, or AVOID), verifies the tool with a local
  runnable demo, writes a claim-backed educational post, and returns a
  structured handoff.
license: MIT
---

# Field Test

Field Test takes an outside tool from "someone sent a link" to a judged, written, and runnable result. Each run produces four outputs: a knowledge-graph ingest, a scored verdict, an educational post with claim metadata, and a local demo.

## Inputs to settle first

Settle these from memory or context, and ask only when one is missing.

- **Source:** a repository URL, documentation site, paper, video, or transcript.
- **Comparison stack:** the systems, products, and pipelines the tool will be compared against.
- **Graph pipeline:** the ingest tools, the graph account, and the naming convention.
- **Publishing target:** the post folder or CMS, the series prefix and number, the preview host, and the style guide.
- **Demo machine:** operating system, hardware, ports already in use, and available local models.
- **Budget:** the cap on paid model calls. Default to free and local tools first.

For long runs, work in the background and acknowledge the request in one line that names the first step.

## Protocol

### Step 1. Primary source audit

- Read the primary source in full: README, documentation, architecture, license, activity (stars, last commit, age), dependencies, and model or infrastructure requirements.
- Follow every linked paper, blog post, video, or weights release.
- For a video or transcript, list every named tool, paper, and repository, and resolve each one to a real URL.
- Record the audit date and the HTTP status of any live site checked.
- If the source is missing, private, or empty, stop and say so. Never invent details.

### Step 2. Knowledge-graph and gap analysis

- Build two graphs, named `<slug>-source-<yyyymmdd>` and `<slug>-<org>-extract-<yyyymmdd>`:
  - **Source graph:** what the tool is and what it claims.
  - **Extract graph:** the actionable findings for the comparison stack.
- Run gap and structural analysis. Record node, edge, statement, modularity, and cluster counts, and note the content gaps and research questions the analysis surfaces.
- If a concept-space or notes folder exists for the topic, add a short entry that links both graphs.

### Step 3. Subsystem comparison and scored verdict

- Use a cartography or repository-mapping skill if one is available.
- Chart the main subsystems, then compare each one with the comparison stack as **exists**, **partial**, or **missing**.
- Score **cost**, **performance**, and **novelty**, and give a reason for each score.
- Give one verdict:
  - **ADOPT:** use the tool as it is.
  - **FORK:** take the code and maintain it.
  - **INSPIRE:** borrow the ideas and conventions, and write any implementation from scratch.
  - **MONITOR:** wait and watch the tool.
  - **AVOID:** do not use the tool.
- List each convention or component worth borrowing, the established research term for it, and where it fits in the comparison stack. List what to skip and why.
- If a benchmark was named, run it only when it is free and light.

### Step 4. Local runnable verification

- If the verdict is anything other than AVOID, clone or reimplement the tool in the projects folder and get it running.
- Prefer local models and containers. Avoid ports already in use, and never stop services that are already running.
- Read keys from environment variables that already exist on the machine. Never copy secrets between machines, and never print them.
- Stay under the paid-spend cap for any smoke test.
- Use only scrubbed or sample data, and never sensitive client material.
- Write `USE-CASES.md` with 2 or 3 applied examples from the comparison stack. Add start and stop scripts, and note the URLs and ports.
- Run the test suite and record the pass count. Take screenshots for the post.

### Step 5. Claim-backed educational writeup

- Write the post in the house style. Lead with the takeaway, use plain language, and filter out client and personal names.
- Give every claim an identifier, its evidence, and a confidence level (claim and entailment metadata).
- Save the post as unpublished or on hold, and link it from the series index.
- Score the post with the writing-quality gate if one exists.
- Publish only a noindex preview, and only after a deploy preflight.

### Step 6. Structured handoff

Send one short message covering:

- What the tool is.
- The verdict and scores.
- The top items worth borrowing.
- The demo status, where to open it, and how to start and stop it.
- The preview link.
- Open decisions and any money spent.

Offer handoffs or tickets as a next step, and create them only when asked.

## Guardrails

- Make no commits, pushes, production publishes, or external messages without an explicit go-ahead.
- Make no paid sign-ups, and spend nothing over the cap without asking.
- Never print or store secrets in notes, posts, or handoffs.
- Never invent details about a missing, private, or empty source.
- Label sample or synthetic data as such, and keep it separate from real observations.
- Report a negative verdict (MONITOR or AVOID) as plainly as a positive one.
