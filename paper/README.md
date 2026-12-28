# Cybernetic AI through Dual-Ended Graph Governance

Bounding Language-Model Agents Between Knowledge Graphs and Stratified Task Hierarchies. Version 7, dated December 28, 2026 (document CAI-PAPER-07, revision of CAI-PAPER-06). Author: Jonny Dubowsky, Sense Collective (jonny@sensecollective.org).

## What the paper covers

Language-model agents can state unsupported facts, skip required steps, and change shared records without a trace. This paper describes dual-ended graph governance, a design pattern that bounds a generative model between knowledge graphs on the input side and a stratified task-dependency graph on the output side in a closed loop of five stages:

1. **Sensing.** Perceptagon is the sensing hardware framework: Arduino code libraries for sensor nodes, application integration on Raspberry Pi and other single-board computers, publish and subscribe transport of readings, and calibration, including remote calibration with field researchers and government agencies.
2. **External memory.** Each user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and all of their knowledge graphs outside model weights.
3. **Schema-checked transformation and stratified execution.** Schema checks and a Hierarchical Task Abstraction Mechanism (HTAM) constrain what a model proposes and in what order operations run.
4. **Human review and signed provenance.** A reviewer approves, revises, or rejects each proposal. Totem records the confirmed statement as a signed W3C RDF 1.1 TriG nanopublication under capability-attenuated authority.
5. **Release.** Confirmed records move to public or institutional distribution, including ATProto records, with an open watershed-monitoring curriculum and public stream dataset as the educational case and ShurIQ as a commercial deployment in market intelligence.

Section 4 describes Perceptagon operation and pairs each operation with established practice in open environmental sensing, volunteer monitoring, and agency calibration. Section 5 describes the geospatial layer combining ARIES / k.LAB semantic modeling and the [UConn CLEAR](https://s.uconn.edu/wshedtool) Local Watershed Assessment Tool across 4,363 Connecticut local basins and 18 Norwalk River Valley Trail access points.

## Reading the paper

| Format | File |
| --- | --- |
| Web reading edition | [cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev](https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/) |
| Print PDF (Version 7, 30 pages) | [cybernetic-ai-thesis.pdf](cybernetic-ai-thesis.pdf) |
| Standalone HTML (Version 7) | [cybernetic-ai-thesis.html](cybernetic-ai-thesis.html) |
| Full Markdown source (Version 7) | [thesis.md](thesis.md) |
| Abstract (Version 7) | [abstract.md](abstract.md) |
| Plain-language introduction | [why-a-stream-reading-needs-a-map.html](why-a-stream-reading-needs-a-map.html) |
| Interactive research poster | [cybernetic-ai-poster.apps.grok.bot](https://cybernetic-ai-poster.apps.grok.bot) |
| Research poster PDF (2 pages) | [cybernetic-ai-research-poster.pdf](cybernetic-ai-research-poster.pdf) |
| Downloadable bundle (Version 7) | [cybernetic-ai-paper-v7.zip](cybernetic-ai-paper-v7.zip) |
| Source repository (GitHub) | [github.com/jonnydubowsky/creek-stream-science](https://github.com/jonnydubowsky/creek-stream-science) |

## Files in this folder

| File | Description |
| --- | --- |
| `thesis.md` | Full Version 7 paper text (`CAI-PAPER-07`, December 28, 2026) |
| `abstract.md` | Version 7 abstract and keywords |
| `cybernetic-ai-thesis.pdf` | Print-ready PDF (30 pages) |
| `cybernetic-ai-thesis.html` | HTML print/web edition with equations and 10 figures |
| `why-a-stream-reading-needs-a-map.html` | Plain-language watershed introduction |
| `cybernetic-ai-poster-v6.html` | Self-contained HTML research poster |
| `cybernetic-ai-research-poster.pdf` | 2-page printable research poster PDF |
| `figures/` | Figures 1 to 10 (4 SVGs, 4 cropped diagrams, 2 Perceptagon figures) |
| `CITATION.cff` | Citation File Format metadata (Version 7) |
| `citation.bib` | BibTeX entry (`CAI-PAPER-07`) |
