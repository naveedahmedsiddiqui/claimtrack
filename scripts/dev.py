from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from services.claims_api.src.app import create_server
with create_server() as server:
    print("ClaimTrack: http://127.0.0.1:8080 — synthetic local demo", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
