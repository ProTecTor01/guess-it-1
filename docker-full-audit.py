#!/usr/bin/env python3
import urllib.request
import json
import time
import subprocess

API_URL = "http://localhost:3000/"
DATASETS = ["1", "2", "3"]
OPPONENTS = {
    "big-range": "big-range",
    "average": "average",
    "median": "median",
    "nic": "nic"
}
REQUIRED_WINS = 3

time.sleep(1)

print("=" * 80)
print("GUESS-IT AUDIT - Full Solution Check via Docker")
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
            return final_score
    except Exception as e:
        print(f"    ERROR in API request: {e}")
        return 0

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
        print(f"    Error reading data from Docker: {e}")
        return []

# Read all datasets from Docker container
datasets = {}
for ds_id in DATASETS:
    datasets[ds_id] = {}
    for i in range(1, 6):
        data = get_data_from_docker(ds_id, i)
        if data:
            datasets[ds_id][i] = data

# Run audit
audit_results = {}
for ds_id in DATASETS:
    print(f"\nData Set {ds_id}:")
    audit_results[ds_id] = {}
    
    for guesser_name, guesser_path in OPPONENTS.items():
        wins = 0
        ties = 0
        losses = 0
        
        for file_id in range(1, 6):
            if file_id not in datasets[ds_id]:
                print(f"    Warning: No data for file {file_id}")
                continue
            
            data = datasets[ds_id][file_id]
            student_score = send_request("./student/script.sh", data)
            opponent_score = send_request(guesser_path, data)
            
            if student_score > opponent_score:
                wins += 1
            elif student_score == opponent_score:
                ties += 1
            else:
                losses += 1
        
        audit_results[ds_id][guesser_name] = {"wins": wins, "ties": ties, "losses": losses}
        
        status = "PASS" if wins >= REQUIRED_WINS else "FAIL"
        print(f"  {guesser_name:15s}: {wins} wins, {ties} ties, {losses} losses  [{status}]")

# Summary
print("\n" + "=" * 80)
print("AUDIT SUMMARY:")
print("=" * 80)

for ds_id in DATASETS:
    print(f"\nData Set {ds_id}:")
    all_pass = True
    for guesser_name in ["big-range", "average", "median", "nic"]:
        result = audit_results[ds_id][guesser_name]
        status = "✓ PASS" if result["wins"] >= REQUIRED_WINS else "✗ FAIL"
        print(f"  {guesser_name:15s}: {status}")
        if result["wins"] < REQUIRED_WINS:
            all_pass = False

print("\n" + "=" * 80)
