import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dreamdiff

class DreamDiffTests(unittest.TestCase):
    def test_propose_merges_same_key(self):
        proposal = dreamdiff.propose([
            {"key": "port", "text": "443"},
            {"key": "port", "text": "443"},
            {"key": "port", "text": "80"},
        ])
        self.assertEqual(proposal["after"], [{"key": "port", "texts": ["443", "80"]}])

    def test_accept_replaces_beliefs(self):
        store = {"beliefs": []}
        proposal = dreamdiff.propose([{"key": "port", "text": "443"}])
        dreamdiff.accept(store, proposal)
        self.assertEqual(store["beliefs"][0]["key"], "port")

    def test_reject_leaves_beliefs(self):
        store = {"beliefs": [{"key": "old", "texts": ["keep"]}]}
        proposal = dreamdiff.propose([{"key": "port", "text": "443"}])
        dreamdiff.reject(store, proposal)
        self.assertEqual(store["beliefs"][0]["key"], "old")

    def test_blank_episode_rejected(self):
        with self.assertRaises(ValueError):
            dreamdiff.propose([{"key": "port", "text": " "}])

if __name__ == "__main__":
    unittest.main()
