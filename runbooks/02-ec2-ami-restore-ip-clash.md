# Runbook 02: EC2 AMI Restore Failed — IP Address Clash

## Symptoms
- Restore of an EC2 instance from an AMI snapshot fails.
- This is an uncommon failure; the observed cause is an IP address clash.

## Root Cause
- The restore request asks for the instance to be restored with the same IP address as the original.
- The original instance has not been terminated yet, so the IP is still in use.
- The restore fails because two instances cannot hold the same IP.

## Resolution
1. Confirm the original instance is still running and holding the requested IP.
2. Obtain the necessary approval from the server owner to terminate the old instance.
3. Terminate the old instance, releasing the IP.
4. Re-run the AMI restore with the same IP.
5. Verify the restored instance is up and reachable on the expected IP.

## Notes
- Never terminate the original instance without explicit server-owner approval, even when it blocks the restore.
- If the owner does not approve termination, restore with a different IP instead and update the requester.
