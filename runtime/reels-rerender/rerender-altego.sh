#!/usr/bin/env bash
# RETIRED 2026-09-05. Use the PowerShell runner instead:
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/reels/rerender-nightly.ps1
#
# Why: this script and the PS runner used different locks, so both could render at
# once. That is exactly the failure that exhausted the box -- surviving copies of
# this script kept rendering for ~50 minutes after the harness reported the task
# killed, and reclaiming them took free commit from 1.0 GB to 5.2 GB. One renderer,
# one lock. The PS runner holds a global mutex and the scheduled task sets
# MultipleInstances=IgnoreNew.
echo "RETIRED. Use: powershell -NoProfile -ExecutionPolicy Bypass -File bin/reels/rerender-nightly.ps1"
exit 64
