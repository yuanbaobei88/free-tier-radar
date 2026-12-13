#!/usr/bin/env python3
"""Check reachability of free-tier provider pages listed in providers.json."""
import json, sys, time, urllib.request, urllib.error
from pathlib import Path

def check(url, timeout=10):
    start = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "free-tier-radar/0.1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, round((time.time() - start) * 1000)
    except urllib.error.HTTPError as e:
        return e.code, round((time.time() - start) * 1000)
    except Exception:
        return None, round((time.time() - start) * 1000)

def main():
    data = json.loads((Path(__file__).parent / "providers.json").read_text())
    results = []
    for p in data:
        status, ms = check(p["url"])
        results.append({**p, "status": status, "ms": ms})
    if "--json" in sys.argv:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            mark = "OK " if r["status"] and r["status"] < 400 else "DOWN"
            print(f"[{mark}] {r['name']:<20} {str(r['status']):<5} {r['ms']:>5}ms  card={r['card_required']}  {r['quota']}")

if __name__ == "__main__":
    main()
