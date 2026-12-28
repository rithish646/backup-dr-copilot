# Runbook 03: Tape Rotation / Auxiliary Copy Jobs Waiting

## Symptoms
- Tape auxiliary copy jobs sit in a waiting state instead of running.
- Usually noticed during daily backup health checks.
- Common causes: the tape in the library is not loaded, or the loaded tape is full.

## First Response
1. Suspend the waiting jobs first, to avoid them failing while the tape issue is resolved.
2. Check the reason for the delay in the console. In most cases, a tape load is required.

## Resolution

### If the last tape used is not full
1. Check for existing tapes and identify the last tape used.
2. Request the on-site engineer to load that tape into the library, giving them the exact tape name.

### If the last tape used is full
1. Note the name/number of the last tape used.
2. Request the on-site engineer to load a new tape.
3. Name the new tape in sequence — for example, if the last tape was 15, the new tape is named 16.

## Recovery
- Once the correct tape is loaded, resume the suspended auxiliary copy jobs.
- Monitor the jobs to completion and confirm the tape rotation is back on schedule.

## Escalation
- Physical tape handling is done by the on-site engineer; provide the exact tape name/sequence to avoid loading the wrong media.
