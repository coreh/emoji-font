#!/bin/bash
# commit.sh "message" file...: commit just these files and push; safe with several workers in one tree.
set -e
cd "$(dirname "$0")/.."
msg=$1; shift
mkdir -p build
exec 9>build/git.lock; flock 9
git add -- "$@"
git diff --cached --quiet -- "$@" && { echo "nothing to commit"; exit 0; }
git commit -q -m "$msg" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FW6kJAM4Nws8zjbSJQU8m3" -- "$@"
for i in 1 2 3 4; do git push -q origin HEAD && break || sleep $((i*3)); done
git log --oneline -1
