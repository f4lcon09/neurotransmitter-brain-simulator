import gzip
import struct
import tempfile
import unittest
from pathlib import Path

import numpy as np

from brain_executor import cortex, surface

CORNERS = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.0]])
SIDES = np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]])


class TestReading(unittest.TestCase):
    def test_freesurfer_surface(self):
        raw = b"\xff\xff\xfemade by test\n\n" + struct.pack(">2i", 3, 1) + np.arange(9, dtype=">f4").tobytes() + np.array([0, 1, 2], ">i4").tobytes()
        points, faces = cortex.read_freesurfer(raw)
        self.assertEqual((points.tolist()[2], faces.tolist()), ([6, 7, 8], [[0, 1, 2]]))
        with self.assertRaises(ValueError):
            cortex.read_freesurfer(b"something else")

    def test_changed_file_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "sub-04.lh.pial").write_bytes(b"other")
            with self.assertRaises(ValueError):
                cortex._read("sub-04.lh.pial", Path(d))


class TestShape(unittest.TestCase):
    def test_reading_on_the_sphere_keeps_corners_and_mixes_inside(self):
        value = np.arange(6.0)[:, None]
        np.testing.assert_allclose(cortex.on_sphere(CORNERS * 5, CORNERS, SIDES, value), value, atol=1e-9)
        np.testing.assert_allclose(cortex.on_sphere(np.array([[1, 1, 1.0]]), CORNERS, SIDES, value), [[2]])

    def test_normals_point_out(self):
        self.assertTrue((np.einsum("ij,ij->i", cortex.normals(CORNERS, SIDES), CORNERS) > .9).all())

    def test_soft_borders_keep_the_region_inside(self):
        faces = np.array([[i, i + 1, i + 2] for i in range(20)])
        regions, shares = cortex.soft_labels(faces, np.array([1] * 11 + [2] * 11), rounds=2)
        self.assertEqual((regions[0, 0], regions[-1, 0]), (1, 2))
        np.testing.assert_allclose(shares.sum(1), 1, atol=1e-6)

    @unittest.skipUnless(cortex.ready() and (cortex.DATA_DIR / "pial_left.gii.gz").exists(), "run: python -m brain_executor fetch")
    def test_real_shape_has_every_region_on_its_side(self):
        s, side = cortex.shape(), np.array([-1 if "_LH_" in n else 1 for n in surface.region_names()])
        self.assertTrue((cortex.region_points()[:, 0] * side > 0).all())
        for k, label in enumerate(s["labels"]):
            soft = cortex.soft_labels(s["faces"], label)[0][:, 0]
            self.assertEqual(set(soft), {0, *(np.flatnonzero(side == (-1, 1)[k]) + 1)})
            self.assertGreater((soft == label).mean(), .99)
        n, f, size = struct.unpack_from("<2If", raw := gzip.decompress(cortex.brain_bytes()))
        self.assertEqual((len(raw), 60 < size < 120), (12 + n * 2 * 19 + f * 6, True))


if __name__ == "__main__":
    unittest.main()
