#!/usr/bin/env python3
import urllib.request
import json
import time
import subprocess

API_URL = "http://localhost:3000/"
DATASETS = ["1"]
REQUIRED_WINS = 3

time.sleep(1)

print("=" * 80)
print("GUESS-IT AUDIT - Debug Check")
print("=" * 80)

def send_request(guesser_path, data):
    """Send a request to the Docker API"""
    payload = json.dumps({"guesser": guesser_path, "data_set": data}).encode()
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
            return final_score, ranges
    except Exception as e:
        print(f"    ERROR in API request: {e}")
        return 0, []

def get_data_from_docker(ds_id, file_id):
    """Read data file from Docker container"""
    try:
        result = subprocess.run(
            ["docker", "exec", "guess-it-audit", "cat", f"/app/data_sets/{ds_id}/{file_id}.txt"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            return [int(x) for x in result.stdout.split() if x.strip()]
        return []
    except Exception as e:
        print(f"    Error reading data: {e}")
        return []

# Test on one data set
ds_id = "1"
file_id = 1

print(f"\nTesting Data Set {ds_id}, File {file_id}:\n")

data = get_data_from_docker(ds_id, file_id)
print(f"Data points: {len(data)}")
print(f"First 10 values: {data[:10]}")
print(f"Range of values: {min(data)} to {max(data)}\n")

guessers = ["student", "big-range", "average", "median", "nic"]
paths = {
    "student": "./student/script.sh",
    "big-range": "big-range",
    "average": "average",
    "median": "median",
    "nic": "nic"
}

results = {}
for name in guessers:
    score, ranges = send_request(paths[name], data)
    results[name] = score
    print(f"{name:15s}:")
    print(f"  Final Score: {score}")
    if ranges:
        print(f"  Correct: {ranges[-1].get('correct', 0)} / {len(data)}")
        print(f"  Last range: {ranges[-1].get('range', 'N/A')}")

print("\n" + "=" * 80)
print("Score Comparison:")
for name in guessers:
    print(f"  {name:15s}: {results[name]}")
print("\nStudent vs others:")
for name in ["big-range", "average", "median", "nic"]:
    diff = results["student"] - results[name]
    winner = "Student" if diff > 0 else ("Tie" if diff == 0 else name)
    print(f"  Student vs {name:12s}: {winner:10s} (diff: {diff:+d})")
