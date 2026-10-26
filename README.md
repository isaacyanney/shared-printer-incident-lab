# Shared printer incident lab

A small, deterministic triage exercise for a fictional multi-site organisation. It turns observations about reachability, shared queue state, stuck jobs and test pages into a suggested fault domain and next check. All cases are synthetic; this project does not access a printer or claim live Windows print-server experience.

## Run

Python 3.10+; no external packages.

```bash
python src/triage.py data/synthetic_cases.json
python -m unittest discover -s tests -v
```

The four cases cover a site-wide unreachable device, a stuck shared queue, a client-specific failure and missing evidence. The output is advisory and preserves uncertainty; it does not clear queues, restart services, change drivers or alter printer settings.

## Incident runbook

1. Confirm affected site, printer name, number of users, business impact and exact error. Avoid collecting document contents.
2. Compare a known working client, a local test page and a shared queue to separate client, service, device and network causes.
3. Check power and physical link locally, then record IP reachability and queue status from an authorised workstation.
4. If jobs are stuck, capture queue and spooler evidence. Seek approval under local change policy before clearing jobs or restarting a shared service; those actions can affect other users.
5. Escalate with ticket ID, timestamps, affected locations, observed results, attempted steps and an owner. Communicate workaround and expected next update.
6. Verify a representative print from the affected user and document resolution without retaining sensitive print jobs.

## Portfolio evidence boundary

The code and unit tests demonstrate reasoning and documentation, not a completed deployment. A later authorised Windows lab could add redacted screenshots and a post-change verification record.
