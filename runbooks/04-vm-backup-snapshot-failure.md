# Runbook 04: VM Backup Snapshot Failure

## Symptoms
- VM backup job fails at the snapshot stage.
- An automated incident is created for the failed job.

## On-Premises VMs — Quiesce Issue
Most on-prem snapshot failures are caused by quiesce issues.

1. Confirm the failure reason from the incident.
2. First step: retrigger the failed backup job.
3. If it still fails, forward the ticket to the Windows team to:
   - Manually delete the old snapshot.
   - Take a manual snapshot with quiesce enabled.
4. Once the Windows team confirms, retrigger the failed backup and monitor it to completion.

## Cloud VMs (Azure) — Communication Issue
Cloud snapshot jobs mostly fail due to communication issues.

1. Check the server status in the Azure portal.
2. If the VM is stopped: check with the cloud team for the reason before retrying.
3. If the VM is running: ask the cloud team to verify the VSS writers are running and stable.
   - If VSS writers are not stable, ask them to restart the necessary services.
4. Check that the backup services on the VM are online; if not, ask the cloud team to restart them.
5. Retrigger the backup once services are confirmed healthy.

## Escalation
- On-prem quiesce/snapshot cleanup: Windows team.
- Azure VM state, VSS writers, and backup services: cloud team.
