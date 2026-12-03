from contextlib import contextmanager
import json
from threading import Thread
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen
from services.claims_api.src.app import create_server

@contextmanager
def running():
    server = create_server(0)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

class HttpTests(unittest.TestCase):
    def test_success_and_errors(self):
        with running() as base:
            with urlopen(base + "/api/claims/CLM-1001", timeout=3) as response:
                data = json.load(response)
                self.assertEqual(data["status"], "received")
                self.assertEqual(set(data), {"id", "status", "next_step"})
                self.assertEqual(response.headers["Cache-Control"], "no-store")
            for path, code in (("CLM-9999", 404), ("bad-id", 400)):
                with self.subTest(path=path), self.assertRaises(HTTPError) as ctx:
                    urlopen(base + "/api/claims/" + path, timeout=3)
                self.assertEqual(ctx.exception.code, code)
                ctx.exception.close()
