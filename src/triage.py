"""Classify synthetic printer evidence without changing a device or queue."""
import argparse
import json
from pathlib import Path

REQUIRED = {"ticket_id", "affected_users", "printer_reachable", "queue_paused", "jobs_stuck", "test_page_prints"}

def classify(case):
    missing = REQUIRED - case.keys()
    if missing:
        raise ValueError("Missing fields: " + ", ".join(sorted(missing)))
    if not isinstance(case["affected_users"], int) or case["affected_users"] < 1:
        raise ValueError("affected_users must be a positive integer")
    for key in REQUIRED - {"ticket_id", "affected_users"}:
        if case[key] is not None and not isinstance(case[key], bool):
            raise ValueError(f"{key} must be true, false or null")
    if case["printer_reachable"] is False:
        focus, next_check, owner = "network_or_device", "Check power, link, IP address and authorised network path.", "network/device support"
    elif case["queue_paused"] is True or case["jobs_stuck"] is True:
        focus, next_check, owner = "queue_or_spooler", "Inspect queue and spooler evidence; confirm scope before approved intervention.", "print service support"
    elif case["test_page_prints"] is True:
        focus, next_check, owner = "client_or_application", "Compare a failing client and application with a known working client.", "desktop support"
    else:
        focus, next_check, owner = "insufficient_evidence", "Collect reachability, queue state, error text and test-page outcome.", "service desk"
    return {"ticket_id": case["ticket_id"], "priority_hint": "high" if case["affected_users"] >= 10 else "normal", "focus": focus, "next_check": next_check, "suggested_owner": owner, "note": "Advisory only. Follow local priority and change policy; verify with user before closure."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("cases",type=Path)
    args=p.parse_args()
    cases=json.loads(args.cases.read_text(encoding="utf-8"))
    if not isinstance(cases,list): raise ValueError("Input must be a JSON list")
    print(json.dumps([classify(case) for case in cases],indent=2,ensure_ascii=False))
if __name__ == "__main__": main()
