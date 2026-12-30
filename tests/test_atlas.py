import tempfile
import unittest
from pathlib import Path

from brain_executor import atlas


class TestAtlas(unittest.TestCase):
    def test_missing_and_altered_files_are_refused(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(FileNotFoundError):
                atlas.connectome(Path(d))
            with self.assertRaises(FileNotFoundError):
                atlas.distances(Path(d))
            (Path(d) / "a4b2.csv").write_text("1\n")
            with self.assertRaises(ValueError):
                atlas.a4b2_z(Path(d))

    @unittest.skipUnless((atlas.DATA_DIR / "sc_weighted.npy").exists(), "run: python -m brain_executor fetch")
    def test_real_data(self):
        self.assertEqual(atlas.connectome().shape, (100, 100))
        z = atlas.a4b2_z()
        self.assertAlmostEqual(z.mean(), 0)
        self.assertAlmostEqual(z.std(), 1)
