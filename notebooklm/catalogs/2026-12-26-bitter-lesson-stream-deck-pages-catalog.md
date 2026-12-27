# Bitter Lesson at the Stream — NotebookLM deck (previous draft)

Source PDF: `/workspace/synthesis-illustrations/2026-12-26-bitter-lesson-stream-deck.pdf`
13 pages, 1344 × 756 pt (16:9). Rendered with `pdftoppm -png -r 150` to 2800 × 1575 px. At 200 dpi the pages would have been about 3733 px wide, above the 2400–2800 target.

Full renders: `/workspace/synthesis-illustrations/2026-12-26-bitter-lesson-stream-deck-pages/slide-01.png` through `slide-13.png`
Watermark-free copies: `/workspace/synthesis-illustrations/2026-12-26-bitter-lesson-stream-deck-pages/cropped/slide-01.png` through `slide-13.png`

## Watermark

Every slide has a small "Gemini Notebook" mark in the bottom-right corner, about x 2576–2786, y 1532–1558. It sits in the outer margin, below the slide frame. The cleaned files keep the full 2800 × 1575 frame: only that rectangle was painted over, by blending the pixels just left and right of it. A pixel diff against the originals shows changes only inside that rectangle. The mark is gone on all 13, and no border or diagram text is clipped.

## Style

Warm paper, navy serif titles, thin blueprint frames, and soft illustrated scenes (isometric basins, satellite beams, contour maps). Handsome as a deck, but closer to illustrated NotebookLM art than the open-paper ink SVGs preferred for custom diagrams. The five fig-zen SVGs in the v2 post remain the better match for that preference. These slides are strongest where they show something the post does not already draw: the canopy cross-section, the statewide CLEAR map, and the Perceptagon/Totem stack.

No slide uses "Creek" as a curriculum or dataset name.

## Slides

| # | Title | What it shows | Factual / naming check | Verdict |
|---|---|---|---|---|
| 01 | The Bitter Lesson at the Stream | Title card. Contour field above a photographic stream, with a sensor housing on a rock and an underwater view of the bed. | Title and subtitle only. No numbers. | Optional hero or social image. Not a replacement for a data figure. |
| 02 | The Bitter Lesson Downstream | Sutton's dogma, IoT gauges / Sentinel / LiDAR feeding a foundation model and a digital twin, plus the restoration goal. | No project numbers. "Digital twin" is the slide's phrase. | Optional addition in "The Bitter Lesson, downstream". Not essential. |
| 03 | Remote Sensing Builds the Map | Connecticut basin map, Long Island Sound, inset of the southwestern cluster. | 4,363 scored basins statewide: matches the post. Inset labeled "Southwestern Cluster, 79 Scored Basins": matches the 79 Norwalk-region basins. | Add. Best map in the deck for the statewide scale the post describes in prose. |
| 04 | The Hidden Half Under the Canopy | Satellite beam stopping at the canopy; cutaway of culverts, strata, silt, old mill dams, septic fields. | R² = 0.50, land cover vs macroinvertebrates: matches the post. | Add. Strongest candidate. Place in "Beneath the canopy" next to, not instead of, the CLEAR basin-anatomy figure. |
| 05 | Decoupling Compute from Physical Reality | Comparison table: Digital ML (Go / Language) vs Ecological ML (Watersheds). | No numbers. Clear contrast. | Optional addition in "The production of ecological knowledge" or "The Bitter Lesson, downstream". |
| 06 | One Prescription Yields Two Outcomes | Illustrated paved harbor reach vs wooded reach, same planted tree, condition-score bars. | Harbor 0.05 → 0.08 (+0.03), 61% of upland paved; other side 0.47 → 0.57 (+0.10). Numbers match. The healthier basin is labeled "Upland Basin", not Second basin 7300-02 in Ridgefield, and neither basin ID is shown. | Skip as a replacement. The map-backed buffer-replanting SVG already shows the same numbers, with basin IDs, towns, and real outlines. |
| 07 | The Simulation Trap | Cycle: hydrodynamic simulator, synthetic data, foundation model, simulator biases. | "within 0.01 for 97.4% of basins" matches the statewide result in the post and in CAI-PAPER-06. It is not the Norwalk check, which is 81 of 82. The slide does not say statewide, so a caption should. | Optional addition in "Simulation and the problem of reference", captioned as statewide. |
| 08 | Bridging Orbit and the Stream Bed | Satellite beam onto a person in a stream with a probe; questions about biofouling and whether a student reading was verified. | No numbers. Matches the local-check argument. | Add in "Where scale is useful" or at the start of "A cybernetic approach". |
| 09 | The Ground Truth Stack | Two layers: Totem provenance graph above Perceptagon hardware. | Perceptagon = sensor hardware framework; Totem = provenance layer in a DKR. Both correct. | Add. Good for the context block or "A cybernetic approach", and a candidate for the paper. |
| 10 | Dual-Ended Graph Governance | Perceptagon → validated context graph → bounded model weights → stratified task graphs, with operator repair returning to the context graph. | Naming is right. Different drawing of the loop already shown by the post's closed-loop figure and the paper's Figure 2. | Optional. Do not replace the existing closed-loop figure unless preferred. More useful to the paper than to the post. |
| 11 | Five Commitments of Environmental AI | Five rows: checkable hardware, memory outside the model, stratified execution, human review, verify the loop. | "45 totem-rs workspace tests and 84 FAIRStation integration runs (458 assertions)": matches. Row 01 says nodes tag observations as "observed, synthetic, stale". That is a status-tag vocabulary, not a claim that published readings are synthetic, but it can be misread. | Optional for the paper's implementation section. Skip for the post, which already has the verification SVG. |
| 12 | Ground Truth in Practice | Topographic NRVT map with numbered points, side panel. | Summary counts are right: 18 access points, 12 mitigation, 6 recovery, 0.05 near the harbor to 0.71 in the headwaters. Point labels are not: 01, 02, and 13 each appear twice, and 04 through 08 do not appear. | Skip until the labels are corrected. Not a substitute for the NRVT transect chart. |
| 13 | A Watershed Won't Trade Compute for Physical Reality | Closing photo of a forest stream, takeaway card, Go deeper link list. | Link names match the post. No Creek. | Skip as a figure. Usable only as a closing or social image. |

## Current figures compared

### bitter-lesson-stream-v2

`/workspace/zip-blog-2026-12-26/site-v2/index.html`, in reading order:

1. Open-paper SVG, buffer replanting on the real Norwalk watershed map: harbor 7300-00-3-R8 0.05 → 0.08, Second basin 7300-02 0.47 → 0.57. Keep.
2. Raster `images/basin-anatomy-clear.png`: CLEAR local basin, upland vs 100-foot buffer. Keep. Slide 04 complements it.
3. Open-paper SVG: CCI at the 18 NRVT access points. Keep. Slide 12 is not a substitute.
4. Raster `images/recovered-index-equations.png`: recovered equations, 97.4% match. Keep.
5. Open-paper SVG: 79-basin scatter and recomputed CCI. Keep.
6. Raster `images/image-e0e698879607898d.jpeg`: Perceptagon nested feedback loops. Keep.
7. Raster `images/image-086ff535dd6c921d.png`: five-stage closed loop. Keep.
8. Open-paper SVG: four-stage classroom loop.
9. Open-paper SVG: system verification, 45/45 and FAIRStation.

Substack kit `/workspace/zip-blog-2026-12-26/substack-kit/images/` has the same nine figures, with `01-buffer-replanting-two-basins.png` as the map-backed version.

### CAI-PAPER-06

`/workspace/repo-link-audit/repo/paper/cybernetic-ai-thesis.html`

1. Figure 1. HTAM stratified task hierarchy (SVG).
2. Figure 2. Five-stage closed loop (SVG).
3. Figure 3. Perceptagon second-order feedback loop (raster, same art as the post).
4. Figure 4. 79 Norwalk basins and 81 of 82 recomputed CCI (SVG).
5. Figure 5. CCI at 18 NRVT access points (SVG).

Nothing in the live post or the paper was edited.
