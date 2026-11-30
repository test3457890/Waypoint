import io
import os
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from graph_discovery import read_graph_json, write_catalog

class BoundsTests(unittest.TestCase):
    def test_response_bound_and_shape(self):
        self.assertEqual(read_graph_json(io.BytesIO(b'{"value":[]}')), {"value": []})
        with patch("graph_discovery.MAX_GRAPH_RESPONSE_BYTES", 8):
            with self.assertRaisesRegex(RuntimeError, "size limit"):
                read_graph_json(io.BytesIO(b" " * 9))
        for body in (b"not json", b"[]", b"\xff"):
            with self.subTest(body=body), self.assertRaises(RuntimeError):
                read_graph_json(io.BytesIO(body))

    def test_catalog_private_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "private-catalog.json"
            write_catalog(path, b"[]")
            self.assertEqual(path.read_bytes(), b"[]")
            if os.name == "posix":
                self.assertEqual(stat.S_IMODE(path.stat().st_mode) & 0o077, 0)
            with self.assertRaises(FileExistsError):
                write_catalog(path, b"other")
            self.assertEqual(path.read_bytes(), b"[]")
