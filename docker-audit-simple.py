#!/usr/bin/env python3
import urllib.request
import json
import time

API_URL = "http://localhost:3000/"

# Test if Docker service is ready
time.sleep(1)

print("=" * 70)
print("GUESS-IT AUDIT - Current Solution via Docker")
print("=" * 70)

# Simple test - send some data and check response
test_data = [103, 105, 189, 160, 158]

results = {}
guessers = {
    "student": "./student/script.sh",
    "big-range": "big-range",
    "average": "average",
    "median": "median",
    "nic": "nic"
}

for name, guesser_path in guessers.items():
    print(f"\nTesting algorithm: {name}")
    payload = json.dumps({"guesser": guesser_path, "data_set": test_data}).encode()
    try:
        req = urllib.request.Request(
            API_URL,
            data=payload,
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read().decode())
            ranges = result.get("ranges", [])
            final_score = ranges[-1]["result"] if ranges and "result" in ranges[-1] else 0
            results[name] = final_score
            print(f"  Final Score: {final_score}")
            print(f"  Correct: {ranges[-1].get('correct', 0)} / {len(test_data)}")
    except Exception as e:
        print(f"  ERROR: {e}")
        results[name] = 0

print("\n" + "=" * 70)
print("Results Summary:")
for name in guessers.keys():
    score = results.get(name, 0)
    print(f"  {name:15s}: {score}")
print("=" * 70)
