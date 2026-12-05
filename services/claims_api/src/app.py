"""Local synthetic-data demo. No authentication; never expose publicly."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from packages.claims_contract.status import STATUSES

ROOT = Path(__file__).resolve().parents[3]
WEB = ROOT / "apps/claimtrack-web/src"
RECORDS = {f"CLM-{1001+i}": state for i, state in enumerate(STATUSES)}
UNKNOWN_CLAIM_MESSAGE = "We couldn't find that claim. Check the claim ID and try again."

def claim_status(claim_id):
    if not re.fullmatch(r"CLM-[0-9]{4}", claim_id):
        raise ValueError("Use a claim ID such as CLM-1001.")
    state = RECORDS[claim_id]
    return {"id": claim_id, "status": state, "next_step": STATUSES[state][1]}

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Avoid copying user-supplied request paths into logs.
        pass

    def reply(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path.startswith("/api/claims/"):
            try:
                self.reply(200, claim_status(path[len("/api/claims/"):]))
            except ValueError as error:
                self.reply(400, {"error": str(error)})
            except KeyError:
                self.reply(404, {"error": UNKNOWN_CLAIM_MESSAGE})
        elif path in ("/", "/index.html"):
            self.path = "/index.html"
            super().do_GET()
        else:
            self.reply(404, {"error": "Not found"})

    def do_HEAD(self):
        self.reply(405, {"error": "Only GET is supported by this demo."})

def create_server(port=8080):
    return ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, directory=str(WEB)))

if __name__ == "__main__":
    with create_server() as server:
        print("ClaimTrack: http://127.0.0.1:8080 (synthetic local demo)")
        server.serve_forever()
