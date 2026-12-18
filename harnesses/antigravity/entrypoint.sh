#!/bin/sh
set -e

if [ -d /home/worker/.gemini ] && [ ! -L /home/worker/.gemini ] && ! rmdir /home/worker/.gemini 2>/dev/null; then
    echo "karas: /home/worker/.gemini is not empty; move it to /home/worker/.antigravity" >&2
    exit 1
fi
ln -sfnT /home/worker/.antigravity /home/worker/.gemini

exec antigravity-credentials /opt/antigravity/bin/agy --dangerously-skip-permissions "$@"
