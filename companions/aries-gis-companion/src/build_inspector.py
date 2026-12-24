#!/usr/bin/env python3
"""Build the local GIS and provenance inspector (static HTML) from the companion outputs."""
import html, json, os, sqlite3, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import companion as C

ROOT = C.ROOT
OUT = C.OUT
SITE = os.path.join(ROOT, "inspector")

COLORS = {"clear_stable": "#DDE9D8", "water": "#9FC3DC", "held_quality": "#B83A1D", "proposed_loss": "#E3A23A"}

def esc(x):
    return html.escape(str(x))

def grid_svg(cells, rows, cols, size=16):
    parts = [f'<svg viewBox="0 0 {cols * size} {rows * size}" role="img" aria-label="Synthetic canopy change grid" class="grid">']
    for c in cells:
        x, y = c["col"] * size, c["row"] * size
        st = c["status"]
        fill = COLORS.get(st, "#eee")
        if st == "proposed_loss" and c.get("review") == "confirmed":
            fill = "#175E3C"
        elif st == "proposed_loss" and c.get("review") == "held":
            fill = "#F4CE92"
        stroke = "#234759" if c["in_buffer"] else "none"
        title = f"r{c['row']}c{c['col']} {c['sub_basin']} {st}" + (f" tier {c['tier']}" if c["tier"] else "") + (f" review {c.get('review')}" if c.get("review") else "")
        parts.append(f'<rect x="{x}" y="{y}" width="{size - 1}" height="{size - 1}" fill="{fill}" stroke="{stroke}" stroke-width="{1.2 if c["in_buffer"] else 0}"><title>{esc(title)}</title></rect>')
    # sub-basin boundaries
    for r in (7, 14):
        parts.append(f'<line x1="0" y1="{r * size}" x2="{cols * size}" y2="{r * size}" stroke="#183240" stroke-width="2" stroke-dasharray="6 4"/>')
    for r, lab in ((3, "SB-UP"), (10, "SB-MID"), (16, "SB-LOW")):
        parts.append(f'<text x="4" y="{r * size}" font-size="17" font-weight="bold" font-family="monospace" fill="#183240">{lab}</text>')
    parts.append("</svg>")
    return "".join(parts)

def soft(v):
    """Allow long identifiers and underscore names to wrap at _ : / and after hyphens, never mid-word."""
    out, in_tag, in_badge = [], False, False
    v = str(v)
    for i, ch in enumerate(v):
        out.append(ch)
        if ch == "<":
            in_tag = True
            if v.startswith('<span class="badge', i):
                in_badge = True
            elif v.startswith("</span", i):
                in_badge = False
        elif ch == ">":
            in_tag = False
        elif not in_tag and not in_badge and ch in "_:/-" and not (ch == ":" and i + 1 < len(v) and v[i + 1].isdigit()):
            out.append("<wbr>")
    return "".join(out)

def table(headers, rows, caption):
    h = "".join(f"<th>{esc(x)}</th>" for x in headers)
    body = ""
    for r in rows:
        body += "<tr>" + "".join(f'<td data-label="{esc(headers[i])}">{soft(v)}</td>' for i, v in enumerate(r)) + "</tr>"
    return f'<div class="tw"><div class="cap">{esc(caption)}</div><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'

def status_badge(s):
    cls = "hold" if s in ("held", "held_for_revisit", "held_unverified", "proposed", "model_proposed", "unreviewed") else "ok"
    return f'<span class="badge {cls}">{esc(s)}</span>'

def build():
    b = json.load(open(os.path.join(OUT, "companion_run.json")))
    os.makedirs(SITE, exist_ok=True)
    db = sqlite3.connect(os.path.join(OUT, "creek-ecosystem-companion.db"))
    db_tables = [(t, db.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]) for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
    trig_path = os.path.join(OUT, "totem_provenance_bundle.trig")
    trig_lines = sum(1 for _ in open(trig_path))
    run = b["run"]
    counts = run["status_counts"]
    queries = [C.observe(c, {"unit": u, "from_year": 2019, "to_year": 2025}, b) for c, u in
               (("canopy_cover_loss", "watershed"), ("canopy_cover_loss", "buffer"),
                ("riparian_sediment_retention", "watershed"), ("stormwater_turbidity_attenuation", "SB-MID"))]

    reg_rows = [[f"<code>{esc(l['layer_id'])}</code>", esc(l["title"]), esc(l["geometry_type"]), esc(l["crs"]),
                 esc(l["spatial_resolution_m"] if l["spatial_resolution_m"] else "vector"), esc(l["temporal_window"] or "n/a"),
                 ", ".join(esc(c) for c in l["concepts"]) or "context unit", f"<code>{esc(l['sha256'][:12])}</code>"] for l in b["registry"]["layers"]]
    concept_rows = [[f"<code>{esc(k)}</code>", esc(v["label"]), esc(v["unit"]), esc(v["kind"])] for k, v in b["registry"]["concepts"].items()]
    patch_rows = [[f"<code>{esc(p['patch_id'])}</code>", esc(p["sub_basin"]), f"{p['area_ha']:.2f}", f"{p['buffer_area_ha']:.2f}",
                   f"{p['tiers']['high']} / {p['tiers']['moderate']} / {p['tiers']['low']}", status_badge(p["review"]), esc(p["review_id"] or "none")]
                  for p in b["patches"]]
    basin_rows = [[esc(x["sub_basin"]), str(x["cells"]), f"{x['proposed_loss_ha']:.2f}", f"{x['confirmed_loss_ha']:.2f}",
                   f"{x['buffer_loss_ha']:.2f}", str(x["held_quality_cells"])] for x in sorted(b["basins"], key=lambda x: x["sub_basin"])]
    est_rows = [[esc(e["sub_basin"]), f"{e['buffer_canopy_fraction_base']:.2f}", f"{e['buffer_canopy_fraction_follow']:.2f}",
                 f"{e['sediment_retention_change_t_yr']:+.3f}", f"{e['change_low_t_yr']:+.3f} to {e['change_high_t_yr']:+.3f}",
                 f"{e['turbidity_attenuation_change_pct']:+.2f}", status_badge(e["status"])] for e in sorted(b["estimates"], key=lambda e: e["sub_basin"])]
    scale_rows = [[esc(c["check"]), status_badge("passed" if c["ok"] else "failed"), esc(c["detail"])] for c in b["scale_alignment"]["checks"]]
    rev_rows = [[esc(r["review_id"]), f"<code>{esc(r['target'])}</code>", status_badge(r["decision"]), esc(r["reviewer_role"]), esc(r["evidence"])] for r in b["reviews"]]
    q_rows = []
    for q in queries:
        req = q["steps"][0].replace("request: ", "")
        if not q["ok"]:
            val = esc(q["error"])
        elif "value" in q:
            val = f"{q['value']} {q['unit']} proposed" + (f"; {q['confirmed_value']} {q['unit']} reviewer-confirmed" if q.get("confirmed_value") is not None else "")
        else:
            key = [k for k in q["results"][0] if k not in ("sub_basin", "change_low_t_yr", "change_high_t_yr", "status")][0]
            val = "; ".join(f"{r['sub_basin']}: {r[key]:+} {q['unit']}" for r in q["results"])
        q_rows.append([esc(req), esc(q["steps"][-1]), val, status_badge(q.get("claim_status", "unresolved"))])
    db_rows = [[f"<code>{esc(t)}</code>", str(n)] for t, n in db_tables]

    legend = "".join(f'<span class="lg"><i style="background:{col}"></i>{lab}</span>' for lab, col in
                     (("Stable canopy", COLORS["clear_stable"]), ("Water", COLORS["water"]),
                      ("Proposed loss, reviewer held", "#F4CE92"), ("Reviewer-confirmed loss", "#175E3C"),
                      ("Held: cloud or shadow", COLORS["held_quality"])))
    legend += '<span class="lg"><i class="buf"></i>Riparian buffer cell (outlined)</span>'

    css = """
@font-face{font-family:"IBM Plex Sans";src:url("fonts/IBMPlexSans-var.ttf") format("truetype");font-weight:100 700;font-display:swap}
@font-face{font-family:"IBM Plex Mono";src:url("fonts/IBMPlexMono-Regular.ttf") format("truetype");font-weight:400;font-display:swap}
@font-face{font-family:"IBM Plex Mono";src:url("fonts/IBMPlexMono-Medium.ttf") format("truetype");font-weight:500;font-display:swap}
:root{--paper:#F7F9FA;--ink:#17232E;--body:#33434F;--muted:#4A5A68;--hair:#C5D1DA;--green:#175E3C;--teal:#234759;--teal-deep:#183240;--signal:#B83A1D}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:"IBM Plex Sans",system-ui,sans-serif;font-size:16px;line-height:1.55;overflow-x:clip;
background-image:linear-gradient(#E3E9EE 1px,transparent 1px),linear-gradient(90deg,#E3E9EE 1px,transparent 1px);background-size:24px 24px}
.console{background:linear-gradient(180deg,var(--teal),var(--teal-deep));color:#EAF1F4;padding:9px 20px;display:flex;gap:12px;align-items:center;font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.07em}
.lamp{width:10px;height:10px;border-radius:50%;display:inline-block;margin-right:5px}.r{background:#D8452B}.a{background:#E9A93A}.g{background:#5DBB7A}
main{max-width:1180px;margin:0 auto;padding:24px 20px 48px}
h1{font-size:30px;line-height:1.2;margin:8px 0 8px}h2{font-size:21px;margin:34px 0 8px;border-top:2px solid var(--ink);padding-top:12px}
.kicker{font-family:"IBM Plex Mono",monospace;font-size:12px;letter-spacing:.08em;color:var(--green);text-transform:uppercase}
.note{background:#fff;border:1px solid var(--hair);border-left:4px solid var(--teal);padding:10px 14px;margin:12px 0}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:14px 0}
.kpi{background:#fff;border:1px solid var(--hair);padding:10px 12px}.kpi b{display:block;font-size:26px;font-family:"IBM Plex Mono",monospace}.kpi span{font-size:13px;color:var(--muted)}
.mapwrap{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:18px;align-items:start}
svg.grid{width:100%;height:auto;background:#fff;border:1px solid var(--hair);padding:4px}
.legend{display:flex;flex-wrap:wrap;gap:8px 16px;margin:8px 0}.lg{display:inline-flex;align-items:center;gap:6px;font-size:14px}.lg i{width:14px;height:14px;display:inline-block;border:1px solid #8A9AA6}.lg i.buf{background:#fff;border:2px solid var(--teal)}
.tw{background:#fff;border:1px solid var(--hair);margin:8px 0 18px;overflow-x:auto}.cap{background:var(--teal-deep);color:#EAF1F4;font-family:"IBM Plex Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;padding:6px 12px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;vertical-align:top;padding:7px 10px;border-bottom:1px solid #DCE4EA}
th{font-family:"IBM Plex Mono",monospace;font-size:11px;text-transform:uppercase;color:var(--muted);background:#F1F5F7;font-weight:500}
code{font-family:"IBM Plex Mono",monospace;font-size:12.5px;overflow-wrap:break-word}
.badge{font-family:"IBM Plex Mono",monospace;font-size:12px;font-weight:600;text-transform:uppercase;white-space:normal}.badge::before{content:"["}.badge::after{content:"]"}
.badge.ok{color:var(--green)}.badge.hold{color:var(--signal)}
td{overflow-wrap:break-word;word-break:normal;hyphens:manual}.badge{white-space:nowrap}
footer{font-family:"IBM Plex Mono",monospace;font-size:12px;color:var(--muted);margin-top:30px}
@media (max-width:899px){.mapwrap{grid-template-columns:minmax(0,1fr)}.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:599px){main{padding:16px 12px 36px}h1{font-size:24px}.tw{overflow-x:visible}table,tbody{display:block}thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
tr{display:flex;flex-wrap:wrap;gap:6px 8px;padding:9px 10px;border-top:1px solid #DCE4EA}td{display:block;flex:1 1 7.5rem;min-width:0;border:0;padding:0;font-size:13.5px}td:first-child{flex:0 0 100%;font-weight:600}
td::before{content:attr(data-label);display:block;font-family:"IBM Plex Mono",monospace;font-size:11.5px;text-transform:uppercase;color:var(--muted)}}
"""
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow"><link rel="icon" href="favicon.ico"><title>Ecosystem Services and GIS Companion Inspector</title><style>{css}</style></head><body>
<div class="console"><span><i class="lamp r"></i><i class="lamp a"></i><i class="lamp g"></i></span><span>[ CONSOLE // ECOSYSTEM SERVICES AND GIS COMPANION // LOCAL INSPECTOR ]</span></div>
<main>
<p class="kicker">Clean-room companion · Synthetic Creek / Norwalk River scenario</p>
<h1>Ecosystem services and GIS companion inspector</h1>
<p>This local inspector shows one run of the companion. It registers GIS layers with their observation concepts, compares a synthetic {run['baseline_year']} baseline canopy grid with a synthetic {run['followup_year']} follow-up, holds cloudy or shadowed cells as unverified, estimates riparian sediment retention and stormwater turbidity attenuation, and exports a TriG provenance bundle plus a SQLite file ready for Datasette and ATProto sharing.</p>
<div class="note"><strong>All data on this page is synthetic.</strong> Totem is the provenance and knowledge layer that records statements and confirmations inside a user's Dynamic Knowledge Repository. Perceptagon is the separate hardware framework. Detected changes and model estimates stay proposed until a reviewer confirms them.</div>
<div class="kpis">
<div class="kpi"><b>{counts.get('proposed_loss', 0)}</b><span>cells flagged as proposed canopy loss</span></div>
<div class="kpi"><b>{counts.get('held_quality', 0)}</b><span>cells held for cloud or shadow</span></div>
<div class="kpi"><b>{sum(1 for p in b['patches'] if p['review'] == 'confirmed')}</b><span>patches confirmed by a reviewer</span></div>
<div class="kpi"><b>{len(b['estimates'])}</b><span>sub-basin ecosystem service estimates</span></div>
</div>
<h2>1. Canopy change grid</h2>
<div class="mapwrap"><div>{grid_svg(b['cells'], run['grid']['rows'], run['grid']['cols'])}<div class="legend">{legend}</div></div>
<div><p>The grid covers {run['grid']['rows']} by {run['grid']['cols']} synthetic cells at {run['resolution_m']:.0f} m. Dashed lines separate the upper, middle and lower sub-basins. Hover or tap a cell to read its status.</p>
<p>The middle sub-basin shows a riparian clearing that follows the channel. The lower sub-basin shows an upland clearing outside the buffer. The upper sub-basin shows partial loss that a reviewer held for a revisit.</p></div></div>
{table(["Sub-basin", "Cells", "Proposed loss (ha)", "Confirmed loss (ha)", "Buffer loss (ha)", "Held cells"], basin_rows, "Change summary by sub-basin")}
<h2>2. Semantic observation requests</h2>
<p>Each request follows the ARIES / k.LAB form "observe concept in context". The companion matches registered layers or a model slot, checks the temporal window, and records the resolution steps.</p>
{table(["Request", "Resolution", "Result", "Claim status"], q_rows, "Resolved observation requests")}
<h2>3. GIS layer registry</h2>
{table(["Layer", "Title", "Geometry", "CRS", "Resolution (m)", "Temporal window", "Concepts", "SHA-256"], reg_rows, "Layer registry")}
{table(["Concept", "Label", "Unit", "Kind"], concept_rows, "Observation concepts")}
<h2>4. Change patches and reviews</h2>
{table(["Patch", "Sub-basin", "Area (ha)", "In buffer (ha)", "High / moderate / low cells", "Review", "Review ID"], patch_rows, "Proposed canopy loss patches")}
{table(["Review", "Target", "Decision", "Reviewer role", "Evidence"], rev_rows, "Review decisions")}
<h2>5. Ecosystem services model slot</h2>
<p>{esc(C.MODEL_SEDIMENT['name'])}. {esc(C.MODEL_SEDIMENT['basis'])}</p>
{table(["Sub-basin", "Buffer canopy 2019", "Buffer canopy 2025", "Retention change (t/yr)", "Uncertainty range (t/yr)", "Turbidity attenuation change (pct)", "Status"], est_rows, "Model-proposed ecosystem service estimates")}
{table(["Check", "Result", "Detail"], scale_rows, "Scale alignment checks")}
<h2>6. Totem-compatible outputs</h2>
<p>The TriG bundle keeps five named graphs: registry, raw observations, model-proposed claims (including held cells), reviewer-confirmed claims, and provenance with the scale checks. The SQLite file passed <code>PRAGMA integrity_check</code> with result <code>{esc(integrity)}</code>.</p>
<p><a href="totem_provenance_bundle.trig" download>Download totem_provenance_bundle.trig</a> ({trig_lines} lines) · <a href="creek-ecosystem-companion.db" download>Download creek-ecosystem-companion.db</a></p>
{table(["SQLite table", "Rows"], db_rows, "creek-ecosystem-companion.db")}
<footer>Run {esc(run['run_id'])} · generated {esc(run['generated_at'])} · synthetic sample data, preview</footer>
</main></body></html>"""
    with open(os.path.join(SITE, "index.html"), "w") as fh:
        fh.write(page)
    import shutil
    for f in ("totem_provenance_bundle.trig", "creek-ecosystem-companion.db"):
        shutil.copy(os.path.join(OUT, f), os.path.join(SITE, f))
    fonts_src = "/workspace/launch-control-hub/dist/fonts"
    os.makedirs(os.path.join(SITE, "fonts"), exist_ok=True)
    for f in ("IBMPlexSans-var.ttf", "IBMPlexMono-Regular.ttf", "IBMPlexMono-Medium.ttf"):
        shutil.copy(os.path.join(fonts_src, f), os.path.join(SITE, "fonts", f))
    with open(os.path.join(SITE, "_headers"), "w") as fh:
        fh.write("/*\n  X-Robots-Tag: noindex, nofollow\n")
    with open(os.path.join(SITE, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\nDisallow: /\n")
    print("built", os.path.join(SITE, "index.html"))

if __name__ == "__main__":
    build()
