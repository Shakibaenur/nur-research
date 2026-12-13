"""End-to-end test of the offline half of the pipeline on synthetic papers.

Run from the repo root:  python3 -m unittest discover tests
No network: papers.json and the texts are written by the test.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = os.path.join(os.path.dirname(__file__), "..", "skills", "evidence-independence", "scripts")

TEXTS = {
    "P01": "We collected the Dhaka Phone Cohort of 300 volunteers. Latency was measured with llama.cpp on MMLU.",
    "P02": "Using the Dhaka Phone Cohort described earlier, we re-analyse energy use. We evaluate on MMLU.",
    "P03": "We train on LibriSpeech 960h and report word error rate.",
    "P04": "Our experiments use the LibriSpeech corpus with a new decoder. Code is built on llama.cpp.",
    "P05": "Latency figures are taken from the Dhaka study [3] and compared with ours.",
    "P06": "Only an abstract is available for this paper.",
}
AUTHORS = {
    "P01": ["Shakiba Nur", "Arif Rahman"], "P02": ["Arif Rahman", "Mina Das"],
    "P03": ["Zechun Liu"], "P04": ["Zhiwei Liu"], "P05": ["Rana Ali"], "P06": ["Rana Ali"],
}
ENTITIES = {
    "_claim": "Phones can run speech and language models efficiently.",
    "P01": {"role": "supports", "role_quote": "Latency was measured with llama.cpp", "entities": [
        {"type": "cohort", "name": "Dhaka Phone Cohort", "canonical": "dhaka-phone-cohort", "own_data": True,
         "quote": "We collected the Dhaka Phone Cohort of 300 volunteers"},
        {"type": "benchmark", "name": "MMLU", "canonical": "mmlu", "quote": "measured with llama.cpp on MMLU"},
        {"type": "code", "name": "llama.cpp", "canonical": "llama.cpp", "quote": "Latency was measured with llama.cpp"}]},
    "P02": {"role": "supports", "role_quote": "we re-analyse energy use", "entities": [
        {"type": "cohort", "name": "Dhaka Phone Cohort", "canonical": "Dhaka Phone Cohort",
         "quote": "Using the Dhaka Phone Cohort described earlier"},
        {"type": "benchmark", "name": "MMLU", "canonical": "mmlu", "quote": "We evaluate on MMLU."}]},
    "P03": {"role": "supports", "role_quote": "report word error rate", "entities": [
        {"type": "dataset", "name": "LibriSpeech 960h", "canonical": "librispeech-960h",
         "quote": "We train on LibriSpeech 960h"}]},
    "P04": {"role": "supports", "role_quote": "with a new decoder", "entities": [
        {"type": "dataset", "name": "LibriSpeech", "canonical": "librispeech",
         "quote": "Our experiments use the LibriSpeech corpus"},
        {"type": "code", "name": "llama.cpp", "canonical": "llama.cpp", "quote": "Code is built on llama.cpp."}]},
    "P05": {"role": "supports", "role_quote": "compared with ours", "entities": [
        {"type": "result_reuse", "name": "Dhaka latency", "canonical": "dhaka-latency", "target": "P01",
         "quote": "Latency figures are taken from the Dhaka study [3]"},
        {"type": "dataset", "name": "invented", "canonical": "imagenet",
         "quote": "We pre-train on ImageNet-21k for 90 epochs"}]},
    "P06": {"role": "supports", "role_quote": "Only an abstract", "entities": []},
    "_aliases": {"librispeech": ["librispeech-960h"]},
}


def run(script, work, *extra):
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), "--work", work] + list(extra),
                          capture_output=True, text=True)


class PipelineTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        w = cls.work = cls.tmp.name
        os.makedirs(os.path.join(w, "text"))
        papers = {}
        for pid, text in TEXTS.items():
            with open(os.path.join(w, "text", pid + ".txt"), "w") as f:
                f.write("TITLE: Paper %s\n\n%s\n" % (pid, text))
            papers[pid] = {"pid": pid, "input": pid, "title": "Paper " + pid,
                           "text_source": "abstract" if pid == "P06" else "pdf", "text_chars": len(text),
                           "authors": [{"name": n, "institutions": []} for n in AUTHORS[pid]], "links": []}
        with open(os.path.join(w, "papers.json"), "w") as f:
            json.dump(papers, f)
        with open(os.path.join(w, "entities.json"), "w") as f:
            json.dump(ENTITIES, f)
        cls.sig = run("extract_signals.py", w)
        cls.chk = run("check_quotes.py", w, "--strip")
        cls.bld = run("build_graph.py", w)
        with open(os.path.join(w, "graph.json")) as f:
            cls.graph = json.load(f)
        cls.levels = {(p["a"], p["b"]): p["level"] for p in cls.graph["pairs"]}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_scripts_ran(self):
        self.assertEqual(self.sig.returncode, 0, self.sig.stderr)
        self.assertEqual(self.bld.returncode, 0, self.bld.stderr)

    def test_invented_quote_is_rejected(self):
        self.assertEqual(self.chk.returncode, 1)
        self.assertIn("We pre-train on ImageNet-21k", self.chk.stdout)
        with open(os.path.join(self.work, "entities.checked.json")) as f:
            kept = json.load(f)
        self.assertNotIn("imagenet", [e["canonical"] for e in kept["P05"]["entities"]])

    def test_shared_cohort_is_strong(self):
        self.assertEqual(self.levels[("P01", "P02")], "STRONG")

    def test_result_reuse_is_strong(self):
        self.assertEqual(self.levels[("P01", "P05")], "STRONG")

    def test_alias_merges_dataset_partial(self):
        # same dataset via alias; Zechun Liu and Zhiwei Liu must NOT count as one author
        self.assertEqual(self.levels[("P03", "P04")], "PARTIAL")

    def test_shared_code_only_is_weak(self):
        self.assertEqual(self.levels[("P01", "P04")], "WEAK")

    def test_abstract_only_is_unknown_and_not_counted(self):
        self.assertEqual(self.levels[("P05", "P06")], "UNKNOWN")
        self.assertNotIn("P06", self.graph["counted"])

    def test_family_counts(self):
        # strict: {P01,P02,P05}, {P03}, {P04} -> 3 ; conservative: {P01,P02,P05}, {P03,P04} -> 2
        self.assertEqual(len(self.graph["families_strict"]), 3)
        self.assertEqual(len(self.graph["families_conservative"]), 2)


if __name__ == "__main__":
    unittest.main()


class PairRuleTest(unittest.TestCase):
    """Direct checks of pair_level for rules the fixture set does not cover."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, SCRIPTS)
        import build_graph
        cls.pair_level = staticmethod(build_graph.pair_level)

    def level(self, a_code, b_code, authors):
        ia, ib = {"code": a_code}, {"code": b_code}
        return self.pair_level("A", "B", ia, ib, {}, authors, [])[0]

    def test_shared_core_code_and_author_is_partial(self):
        self.assertEqual(self.level({"mllm": {}}, {"mllm": {}}, ["Mengwei Xu"]), "PARTIAL")

    def test_baseline_only_code_with_shared_author_stays_weak(self):
        # one paper builds on llama.cpp, the other only compares against it
        self.assertEqual(self.level({"llama.cpp": {}}, {"llama.cpp": {"baseline": True}}, ["Ting Cao"]), "WEAK")
