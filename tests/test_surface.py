import base64
import gzip
import struct
import tempfile
import unittest
import zlib
from pathlib import Path

import numpy as np

from brain_executor import surface


class TestSurface(unittest.TestCase):
    def test_gifti(self):
        def array(a, intent, kind):
            data = base64.b64encode(zlib.compress(a.tobytes())).decode()
            return f'<DataArray Intent="{intent}" DataType="{kind}" Dim0="{a.shape[0]}" Dim1="3"><Data>{data}</Data></DataArray>'
        p, f = np.arange(12, dtype="<f4").reshape(4, 3), np.array([[0, 1, 2], [1, 2, 3]], "<i4")
        xml = "<GIFTI>" + array(p, "NIFTI_INTENT_POINTSET", "NIFTI_TYPE_FLOAT32") + array(f, "NIFTI_INTENT_TRIANGLE", "NIFTI_TYPE_INT32") + "</GIFTI>"
        points, faces = surface.read_gifti(gzip.compress(xml.encode()))
        np.testing.assert_array_equal(points, p)
        np.testing.assert_array_equal(faces, f)

    def test_annot(self):
        def text(s):
            return struct.pack(">i", len(s) + 1) + s.encode() + b"\0"
        color = 10 + (20 << 8) + (30 << 16)
        raw = struct.pack(">7i", 3, 0, color, 1, 0, 2, color) + struct.pack(">3i", 1, -2, 1) + text("x") + struct.pack(">2i", 1, 0) \
            + text("7Networks_LH_Vis_1") + struct.pack(">4i", 10, 20, 30, 0)
        self.assertEqual(list(surface.read_annot(raw)), ["7Networks_LH_Vis_1", "", "7Networks_LH_Vis_1"])

    def test_altered_file_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "pial_left.gii.gz").write_bytes(b"x")
            with self.assertRaises(ValueError):
                surface._read("pial_left.gii.gz", Path(d))

    @unittest.skipUnless((surface.DATA_DIR / "pial_left.gii.gz").exists(), "run: python -m brain_executor fetch")
    def test_real_mesh_has_every_region_on_its_side(self):
        p, f, region = surface.mesh()
        self.assertEqual(set(region), set(range(101)))
        self.assertLess(len(p), 65536)  # triangles are sent as uint16
        x = p[f[:, 0], 0]
        self.assertLess(x[(region >= 1) & (region <= 50)].mean(), 0)
        self.assertGreater(x[region > 50].mean(), 0)
