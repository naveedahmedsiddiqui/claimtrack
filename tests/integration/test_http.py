from contextlib import contextmanager
import json
from threading import Thread
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from services.claims_api.src.app import UNKNOWN_CLAIM_MESSAGE, create_server

GUIDANCE = "We couldn't find that claim. Check the claim ID and try again."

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

    def fetch_error(self, url, method="GET"):
        with self.assertRaises(HTTPError) as ctx:
            urlopen(Request(url, method=method), timeout=3)
        error = ctx.exception
        try:
            return error.code, error.headers, error.read()
        finally:
            error.close()

    def test_unknown_claim_guidance(self):
        with running() as base:
            for claim_id in ("CLM-9999", "CLM-0000", "CLM-1005"):
                with self.subTest(claim_id=claim_id):
                    code, headers, raw = self.fetch_error(base + "/api/claims/" + claim_id)
                    self.assertEqual(code, 404)
                    body = json.loads(raw)
                    self.assertEqual(body, {"error": UNKNOWN_CLAIM_MESSAGE})
                    self.assertEqual(body, {"error": GUIDANCE})
                    self.assertEqual(set(body), {"error"})
                    self.assertNotIn("CLM-", body["error"])
                    self.assertEqual(headers["Content-Type"], "application/json")
                    self.assertEqual(headers["Cache-Control"], "no-store")
                    self.assertEqual(headers["X-Content-Type-Options"], "nosniff")

    def test_malformed_message_unchanged(self):
        with running() as base:
            code, _, raw = self.fetch_error(base + "/api/claims/bad-id")
            self.assertEqual(code, 400)
            self.assertEqual(json.loads(raw)["error"], "Use a claim ID such as CLM-1001.")

    def test_unknown_path_unchanged(self):
        with running() as base:
            code, _, raw = self.fetch_error(base + "/api/unknown-path")
            self.assertEqual(code, 404)
            self.assertEqual(json.loads(raw)["error"], "Not found")

    def test_head_rejected(self):
        with running() as base:
            code, _, _ = self.fetch_error(base + "/api/claims/CLM-1001", method="HEAD")
            self.assertEqual(code, 405)
