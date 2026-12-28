# Runbook 01: Backup Job Failed — Media Agent Unreachable

## Symptoms
- Backup jobs start failing for multiple servers that share the same media agent.
- Automated incident creation generates separate incidents for each failed server related to that media agent.

## First Response
1. Check the failure reason recorded in the incidents to confirm they share a common cause (media agent unreachable).
2. Consolidate the related incidents into a single ticket.
3. Update the ticket worknotes with the full list of affected servers, so the failed backups can be retriggered once the issue is resolved.

## Diagnosis
1. Open the backup console and check the media agent status.
2. If the media agent shows offline in the console, open a command prompt and ping the media agent to check whether the server itself is online.

## Resolution

### If the media agent server responds to ping (online, but services down)
1. Restart the media agent services from the backup console.
2. Trigger one backup as a trial to verify recovery before retriggering the full list.

### If the media agent server does not respond (offline)
1. If you have access, log in to the media agent server, check the service status, and restart the services.
2. If you do not have access, engage the Windows or cloud team to bring the media agent back online.

## Recovery
- Once the media agent is online and the trial backup succeeds, retrigger the failed backups using the server list recorded in the ticket worknotes.
- Monitor the retriggered jobs to completion and update the consolidated ticket.

## Escalation
- No access to the media agent server: Windows team (on-prem) or cloud team (cloud-hosted) to restore the server/services.
