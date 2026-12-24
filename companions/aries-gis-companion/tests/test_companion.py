"""Automated tests for the clean-room ecosystem services and GIS companion."""
import copy, json, os, sqlite3, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
import companion as C  # noqa: E402

BUNDLE = None

def setUpModule():
    global BUNDLE
    subprocess.run([sys.executable, os.path.join(ROOT, "src", "generate_sample_data.py")], check=True, capture_output=True)
    BUNDLE = C.run_pipeline()

def grids():
    reg = C.build_registry()
    lb = next(l for l in reg["layers"] if l["role"] == "baseline")
    lf = next(l for l in reg["layers"] if l["role"] == "followup")
    bf, base = C.load_grid(C.DATA, lb)
    ff, foll = C.load_grid(C.DATA, lf)
    return reg, bf, base, ff, foll


class TestRegistry(unittest.TestCase):
    def test_layers_declare_crs_resolution_time_and_hash(self):
        reg = BUNDLE["registry"]
        self.assertEqual(len(reg["layers"]), 4)
        for l in reg["layers"]:
            self.assertEqual(l["crs"], "EPSG:4326")
            self.assertEqual(len(l["sha256"]), 64)
            self.assertTrue(l["synthetic"])
        rasters = [l for l in reg["layers"] if l["role"] in ("baseline", "followup")]
        for l in rasters:
            self.assertEqual(l["spatial_resolution_m"], 20.0)
            self.assertIn("/", l["temporal_window"])
            self.assertIn("canopy_vegetation_index", l["concepts"])

    def test_concepts_have_units(self):
        for cid, c in BUNDLE["registry"]["concepts"].items():
            self.assertTrue(c["unit"], cid)
        self.assertEqual(BUNDLE["registry"]["concepts"]["riparian_sediment_retention"]["unit"], "t/yr")

    def test_hashes_match_files(self):
        for l in BUNDLE["registry"]["layers"]:
            self.assertEqual(l["sha256"], C.sha256_file(os.path.join(C.DATA, l["file"])))


class TestIndices(unittest.TestCase):
    def test_normalized_difference(self):
        self.assertAlmostEqual(C.normalized_difference(0.36, 0.045), (0.36 - 0.045) / (0.36 + 0.045))

    def test_normalized_difference_guards(self):
        self.assertIsNone(C.normalized_difference(0, 0))
        self.assertIsNone(C.normalized_difference(None, 0.2))
        self.assertIsNone(C.normalized_difference(float("nan"), 0.2))

    def test_forest_cells_have_high_baseline_ndvi(self):
        cells = [c for c in BUNDLE["cells"] if c["status"] != "water"]
        self.assertGreater(sum(1 for c in cells if c["ndvi_base"] > 0.5) / len(cells), 0.95)


class TestChangeDetection(unittest.TestCase):
    def test_status_counts(self):
        c = BUNDLE["run"]["status_counts"]
        self.assertEqual(sum(c.values()), 600)
        self.assertEqual(c["water"], 20)
        self.assertEqual(c["held_quality"], 11)
        self.assertEqual(c["proposed_loss"], 30)

    def test_cloudy_and_shadow_cells_are_held(self):
        held = [c for c in BUNDLE["cells"] if c["status"] == "held_quality"]
        self.assertTrue(all(c["scl_follow"] in C.BAD_SCL or c["scl_base"] in C.BAD_SCL for c in held))
        self.assertEqual(sum(1 for c in held if c["scl_follow"] == 9), 10)
        self.assertEqual(sum(1 for c in held if c["scl_follow"] == 3), 1)

    def test_held_cells_never_counted_as_loss(self):
        for c in BUNDLE["cells"]:
            if c["status"] == "held_quality":
                self.assertIsNone(c["tier"])
                self.assertNotIn("patch_id", c)

    def test_speckle_removed(self):
        cells = {(c["row"], c["col"]): c for c in BUNDLE["cells"]}
        for rc in ((5, 4), (18, 8)):
            self.assertTrue(cells[rc]["raw_loss"])
            self.assertEqual(cells[rc]["status"], "clear_stable")

    def test_riparian_strip_kept_by_default_filter(self):
        mid = next(p for p in BUNDLE["patches"] if p["patch_id"] == "patch:SB-MID:A")
        self.assertEqual(mid["cells"], 12)
        self.assertEqual(mid["buffer_cells"], 8)

    def test_open_close_morphology_erases_diagonal_riparian_strip(self):
        reg, bf, base, ff, foll = grids()
        res, _ = C.detect_change(bf, base, ff, foll, {"morphology": "open_close"})
        mid_loss = [k for k, v in res.items() if v["status"] == "proposed_loss" and 8 <= k[0] <= 11]
        self.assertEqual(mid_loss, [])

    def test_three_patches_labeled(self):
        ids = [p["patch_id"] for p in BUNDLE["patches"]]
        self.assertEqual(ids, ["patch:SB-UP:A", "patch:SB-MID:A", "patch:SB-LOW:A"])

    def test_evidence_tiers(self):
        self.assertEqual(C.evidence_tier(0.25, 0.10, 0.22), "low")
        self.assertEqual(C.evidence_tier(0.25, 0.21, 0.22), "moderate")
        self.assertEqual(C.evidence_tier(0.40, 0.30, 0.22), "high")

    def test_grid_mismatch_raises(self):
        reg, bf, base, ff, foll = grids()
        bad = dict(ff, resolution_m=10.0)
        with self.assertRaises(ValueError):
            C.detect_change(bf, base, bad, foll)

    def test_context_assignment(self):
        for c in BUNDLE["cells"]:
            self.assertIn(c["sub_basin"], ("SB-UP", "SB-MID", "SB-LOW"))
        buf = [c for c in BUNDLE["cells"] if c["in_buffer"]]
        self.assertTrue(all(c["status"] != "water" for c in buf))
        self.assertGreater(len(buf), 60)


class TestReviews(unittest.TestCase):
    def test_reviews_applied(self):
        by = {p["patch_id"]: p for p in BUNDLE["patches"]}
        self.assertEqual(by["patch:SB-MID:A"]["review"], "confirmed")
        self.assertEqual(by["patch:SB-LOW:A"]["review"], "confirmed")
        self.assertEqual(by["patch:SB-UP:A"]["review"], "held")

    def test_confirmed_hectares(self):
        b = {x["sub_basin"]: x for x in BUNDLE["basins"]}
        self.assertAlmostEqual(b["SB-MID"]["confirmed_loss_ha"], 0.48)
        self.assertAlmostEqual(b["SB-UP"]["confirmed_loss_ha"], 0.0)
        self.assertAlmostEqual(b["SB-UP"]["proposed_loss_ha"], 0.12)


class TestScaleAlignment(unittest.TestCase):
    def test_default_aligned(self):
        self.assertTrue(BUNDLE["scale_alignment"]["aligned"])
        self.assertEqual([c["check"] for c in BUNDLE["scale_alignment"]["checks"]],
                         ["crs", "spatial_resolution", "temporal_window", "units"])

    def test_resolution_mismatch_detected(self):
        inputs = [{"crs": "EPSG:4326", "spatial_resolution_m": 250, "temporal_window": "2019-07-01/2019-08-31"}]
        r = C.check_scale_alignment(C.MODEL_SEDIMENT, inputs)
        self.assertFalse(r["aligned"])

    def test_crs_mismatch_detected(self):
        inputs = [{"crs": "EPSG:3857", "spatial_resolution_m": 20, "temporal_window": "2019-07-01/2019-08-31"}]
        self.assertFalse(C.check_scale_alignment(C.MODEL_SEDIMENT, inputs)["aligned"])

    def test_season_mismatch_detected(self):
        inputs = [{"crs": "EPSG:4326", "spatial_resolution_m": 20, "temporal_window": "2019-01-01/2019-02-28"},
                  {"crs": "EPSG:4326", "spatial_resolution_m": 20, "temporal_window": "2025-07-01/2025-08-31"}]
        r = C.check_scale_alignment(C.MODEL_SEDIMENT, inputs)
        self.assertFalse(next(c for c in r["checks"] if c["check"] == "temporal_window")["ok"])


class TestEcosystemServices(unittest.TestCase):
    def est(self):
        return {e["sub_basin"]: e for e in BUNDLE["estimates"]}

    def test_middle_basin_retention_declines(self):
        e = self.est()["SB-MID"]
        self.assertLess(e["sediment_retention_change_t_yr"], 0)
        self.assertLess(e["turbidity_attenuation_change_pct"], 0)

    def test_lower_basin_buffer_unchanged(self):
        e = self.est()["SB-LOW"]
        self.assertEqual(e["sediment_retention_change_t_yr"], 0.0)

    def test_uncertainty_bounds_bracket_estimate(self):
        for e in BUNDLE["estimates"]:
            self.assertLessEqual(e["change_low_t_yr"], e["sediment_retention_change_t_yr"])
            self.assertGreaterEqual(e["change_high_t_yr"], e["sediment_retention_change_t_yr"])
            self.assertGreaterEqual(e["relative_uncertainty"], 0.15)

    def test_held_share_widens_uncertainty(self):
        reg = BUNDLE["registry"]
        results = {(c["row"], c["col"]): dict(c) for c in BUNDLE["cells"]}
        base, _ = C.run_sediment_model(results, reg)
        victim = next(k for k, v in results.items() if v["sub_basin"] == "SB-MID" and v["in_buffer"] and v["status"] == "clear_stable")
        results[victim]["status"] = "held_quality"
        wider, _ = C.run_sediment_model(results, reg)
        a = next(e for e in base if e["sub_basin"] == "SB-MID")
        b = next(e for e in wider if e["sub_basin"] == "SB-MID")
        self.assertGreater(b["relative_uncertainty"], a["relative_uncertainty"])

    def test_scale_mismatch_holds_estimates(self):
        reg = copy.deepcopy(BUNDLE["registry"])
        for l in reg["layers"]:
            if l["role"] == "followup":
                l["spatial_resolution_m"] = 250
        results = {(c["row"], c["col"]): c for c in BUNDLE["cells"]}
        est, align = C.run_sediment_model(results, reg)
        self.assertFalse(align["aligned"])
        self.assertTrue(all(e["status"] == "held_scale_mismatch" for e in est))

    def test_estimates_are_model_proposed(self):
        self.assertTrue(all(e["status"] == "model_proposed" for e in BUNDLE["estimates"]))


class TestObserve(unittest.TestCase):
    def test_observe_canopy_loss(self):
        q = C.observe("canopy_cover_loss", {"unit": "SB-MID", "from_year": 2019, "to_year": 2025}, BUNDLE)
        self.assertTrue(q["ok"])
        self.assertAlmostEqual(q["value"], 0.48)
        self.assertEqual(q["claim_status"], "proposed")

    def test_observe_buffer_confirmed(self):
        q = C.observe("canopy_cover_loss", {"unit": "buffer", "from_year": 2019, "to_year": 2025}, BUNDLE)
        self.assertAlmostEqual(q["value"], 0.44)
        self.assertAlmostEqual(q["confirmed_value"], 0.32)

    def test_observe_service(self):
        q = C.observe("riparian_sediment_retention", {"unit": "watershed"}, BUNDLE)
        self.assertTrue(q["ok"])
        self.assertEqual(len(q["results"]), 3)
        self.assertEqual(q["claim_status"], "model_proposed")

    def test_unknown_concept_and_unit(self):
        self.assertFalse(C.observe("fish_count", {"unit": "watershed"}, BUNDLE)["ok"])
        self.assertFalse(C.observe("canopy_cover_loss", {"unit": "SB-XX"}, BUNDLE)["ok"])

    def test_temporal_mismatch(self):
        q = C.observe("canopy_cover_loss", {"unit": "watershed", "from_year": 2010}, BUNDLE)
        self.assertFalse(q["ok"])


class TestTriG(unittest.TestCase):
    path = os.path.join(C.OUT, "totem_provenance_bundle.trig")

    def test_five_named_graphs(self):
        text = open(self.path).read()
        for g in ("registry", "observations", "proposed", "confirmed", "provenance"):
            self.assertIn(f"<{C.BASE_IRI}graph/{g}> {{", text)

    def test_balanced_braces(self):
        text = open(self.path).read()
        self.assertEqual(text.count("{"), text.count("}"))
        self.assertEqual(text.count("{"), 5)

    def test_parses_with_rdflib_if_available(self):
        py = os.path.join(ROOT, ".venv-check", "bin", "python")
        if not os.path.exists(py):
            self.skipTest("rdflib check environment not installed")
        code = ("from rdflib import Dataset\n"
                "d=Dataset()\n"
                f"d.parse({self.path!r}, format='trig')\n"
                "print(len(d), len([g for g in d.graphs() if len(g)]))")
        out = subprocess.run([py, "-c", code], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        quads, graphs = map(int, out.stdout.split())
        self.assertEqual(graphs, 5)
        self.assertGreater(quads, 1000)

    def test_proposed_and_confirmed_separated(self):
        text = open(self.path).read()
        proposed = text.split(f"<{C.BASE_IRI}graph/proposed>")[1].split(f"<{C.BASE_IRI}graph/confirmed>")[0]
        confirmed = text.split(f"<{C.BASE_IRI}graph/confirmed>")[1].split(f"<{C.BASE_IRI}graph/provenance>")[0]
        self.assertIn("HeldQualityCell", proposed)
        self.assertIn("EcosystemServiceEstimate", proposed)
        self.assertNotIn("ConfirmedClaim", proposed)
        self.assertEqual(confirmed.count("a cg:ConfirmedClaim"), 2)
        self.assertIn("held_for_revisit", confirmed)

    def test_boolean_literals_valid(self):
        text = open(self.path).read()
        self.assertNotIn('"True"^^xsd:boolean', text)
        self.assertNotIn('"False"^^xsd:boolean', text)


class TestSQLite(unittest.TestCase):
    path = os.path.join(C.OUT, "creek-ecosystem-companion.db")

    def test_integrity_and_tables(self):
        c = sqlite3.connect(self.path)
        self.assertEqual(c.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        tables = {t for (t,) in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        for t in ("_dataset", "layers", "concepts", "grid_cells", "change_patches", "held_quality_cells",
                  "ecosystem_service_estimates", "scale_alignment_checks", "review_decisions"):
            self.assertIn(t, tables)
        self.assertEqual(c.execute("SELECT COUNT(*) FROM grid_cells").fetchone()[0], 600)
        self.assertEqual(c.execute("SELECT COUNT(*) FROM held_quality_cells").fetchone()[0], 11)
        c.close()

    def test_sqlite_header(self):
        with open(self.path, "rb") as fh:
            self.assertEqual(fh.read(16), b"SQLite format 3\x00")

    def test_claim_status_separation(self):
        c = sqlite3.connect(self.path)
        st = dict(c.execute("SELECT patch_id, claim_status FROM change_patches").fetchall())
        self.assertEqual(st["patch:SB-MID:A"], "reviewer_confirmed")
        self.assertEqual(st["patch:SB-UP:A"], "held_for_revisit")
        est = {r[0] for r in c.execute("SELECT claim_status FROM ecosystem_service_estimates")}
        self.assertEqual(est, {"model_proposed"})
        meta = dict(c.execute("SELECT key, value FROM _dataset").fetchall())
        self.assertEqual(meta["intended_record"], "town.dbshare.database")
        self.assertEqual(meta["synthetic"], "true")
        c.close()

    def test_datasette_style_queries(self):
        c = sqlite3.connect(self.path)
        n = c.execute("SELECT COUNT(*) FROM grid_cells WHERE in_riparian_buffer = 1 AND status = 'proposed_loss'").fetchone()[0]
        self.assertEqual(n, 11)
        c.close()


class TestCleanRoom(unittest.TestCase):
    def test_only_standard_library_imports(self):
        import ast
        allowed = set(sys.stdlib_module_names)
        for f in ("companion.py", "generate_sample_data.py", "build_inspector.py"):
            tree = ast.parse(open(os.path.join(ROOT, "src", f)).read())
            for node in ast.walk(tree):
                names = []
                if isinstance(node, ast.Import):
                    names = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module:
                    names = [node.module.split(".")[0]]
                for n in names:
                    self.assertIn(n, allowed | {"companion"}, f"{f} imports {n}")

    def test_no_source_repo_code_copied(self):
        """No 60-character line from the audited repo appears in the companion source."""
        repo = os.path.join(ROOT, "audit", "DEFORESTATION-SCANNER")
        if not os.path.isdir(repo):
            self.skipTest("audit clone not present")
        src_lines = set()
        for f in ("companion.py", "generate_sample_data.py", "build_inspector.py"):
            for line in open(os.path.join(ROOT, "src", f)):
                line = line.strip()
                if len(line) >= 60:
                    src_lines.add(line)
        hits = []
        for dp, _, fs in os.walk(repo):
            if ".git" in dp:
                continue
            for f in fs:
                if f.endswith((".js", ".py", ".html", ".css", ".md")):
                    for line in open(os.path.join(dp, f), errors="ignore"):
                        if line.strip() in src_lines:
                            hits.append(line.strip())
        self.assertEqual(hits, [])


class TestScripts(unittest.TestCase):
    def test_start_and_stop_scripts_exist(self):
        for f in ("start.sh", "stop.sh"):
            p = os.path.join(ROOT, f)
            self.assertTrue(os.path.exists(p))
            self.assertTrue(os.access(p, os.X_OK))

    def test_inspector_built(self):
        subprocess.run([sys.executable, os.path.join(ROOT, "src", "build_inspector.py")], check=True, capture_output=True)
        page = open(os.path.join(ROOT, "inspector", "index.html")).read()
        self.assertIn("noindex", page)
        self.assertIn("synthetic", page.lower())
        self.assertNotIn("scrollIntoView", page)


if __name__ == "__main__":
    unittest.main(verbosity=2)
