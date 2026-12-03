"""Cloud Run entry point for the private synthetic-data exercise."""
import os
from functools import partial
from http.server import ThreadingHTTPServer

from services.claims_api.src.app import Handler, WEB

if __name__ == "__main__":
    handler = partial(Handler, directory=str(WEB))
    with ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8080"))), handler) as server:
        server.serve_forever()
