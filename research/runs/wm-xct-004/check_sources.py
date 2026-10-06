"""Read-only HTTP checks of the admitted source URLs; no source bodies retained."""
import concurrent.futures
import hashlib
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent

def check(source):
    row = {"source_id": source["id"], "url": source["url"], "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        request = urllib.request.Request(source["url"], headers={"User-Agent": "Mozilla/5.0 (source verification)"})
        with urllib.request.urlopen(request, timeout=35) as response:
            body = response.read()
            row.update(http_status=response.status, final_url=response.url, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
            lower = body.lower()
            row["possible_challenge"] = any(token in lower for token in (b"verify that you're not a robot", b"just a moment...", b"access denied", b"enable javascript and cookies to continue"))
    except urllib.error.HTTPError as error:
        row.update(http_status=error.code, error=error.reason)
    except Exception as error:
        row.update(http_status=None, error=type(error).__name__ + ": " + str(error))
    return row

if __name__ == "__main__":
    sources = json.loads((HERE / "codex.result.json").read_text(encoding="utf-8"))["sources"]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(check, sources))
    report = {"model_id": "WM-XCT-004", "method": "HTTPS GET with redirects, certificate verification and response-body hashing; HTTP success is not substantive verification", "sources": rows, "source_count": len(rows), "http_200_count": sum(row.get("http_status") == 200 for row in rows)}
    (HERE / "source-http-checks.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
