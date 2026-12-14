#!/bin/sh
# Show current paper-lab status (read-only). Usage: ./status.sh
R=RawAgent2407/pm-us-paper-lab
echo "=== runs ==="; gh run list -R $R --limit 5
for f in STATUS.md REPORT.md; do echo; echo "=== $f ==="; gh api "repos/$R/contents/$f?ref=data" -H "Accept: application/vnd.github.raw" 2>/dev/null || echo "(not yet)"; done
