#!/usr/bin/env python3
import urllib.request
import json
import os
from pathlib import Path

url = "http://localhost:3000/api/guess"
data_sets = ["1", "2", "3"]
opponents = ["big-range", "average", "median", "nic"]

print("=" * 60)
print("GUESS-IT AUDIT (via Docker)")
print("=" * 60)

for ds in data_sets:
    print(f"\nData {ds}:")
    for opponent in opponents:
        wins = 0
        losses = 0
        ties = 0
        details = []
        
        for fn in range(1, 6):
            data_path = Path(f"tester-temp/guess-it-dockerized/guess-it-dockerized/data_sets/{ds}/{fn}.txt")
            if not data_path.exists():
                print(f"  {opponent}: DATA FILE NOT FOUND at {data_path}")
                break
                
            with open(data_path) as f:
                data = f.read()
            
            # Send to API - need to get score from student vs algorithm
            payload = json.dumps({"data": data, "algorithm": opponent}).encode()
            try:
                with urllib.request.urlopen(url, payload, timeout=10) as resp:
                    result = json.loads(resp.read())
                    score = result.get("result", 0)
                    details.append((fn, score))
                    print(f"    File {fn}: {opponent}={score}", end="")
            except Exception as e:
                print(f"    File {fn}: ERROR - {e}", end="")
        
        print(f"\n  {opponent}: (need to compare scores)")

print("\n" + "=" * 60)
print("Note: Docker HTTP API provides aggregate scoring, not individual opponent comparison.")
print("=" * 60)
