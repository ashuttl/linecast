#!/bin/sh
# Fail when a scheduled workflow has stopped running.
#
# Usage: schedule_watch.sh <workflow file> <days> [<workflow file> <days> ...]
#
# Needs gh, GH_TOKEN and GH_REPO in the environment (the workflow sets
# them). GitHub turns off the schedules of a repository that has been
# quiet for sixty days, and drops a run now and then; either way
# nothing fails, as nothing has run. This asks when each last finished
# a scheduled run, whatever came of it: a run that failed has its own
# way of saying so.
set -eu

stopped=0
while [ "$#" -ge 2 ]; do
    workflow=$1
    days=$2
    shift 2
    last=$(gh run list --workflow "$workflow" --event schedule --status completed \
           --limit 1 --json createdAt --jq '.[0].createdAt // empty')
    # seconds since, reckoned by jq: date(1) reads a time differently
    # on Linux and on a Mac
    age=$(printf '"%s"' "$last" | jq 'if . == "" then empty else now - fromdate | floor end')
    if [ -z "$age" ]; then
        echo "::error title=Schedule stopped::$workflow has no scheduled run on record"
        stopped=1
    elif [ "$age" -gt $((days * 86400)) ]; then
        echo "::error title=Schedule stopped::$workflow last ran on schedule $last. If GitHub has turned it off: gh workflow enable $workflow"
        stopped=1
    else
        echo "$workflow last ran on schedule $last"
    fi
done
exit "$stopped"
