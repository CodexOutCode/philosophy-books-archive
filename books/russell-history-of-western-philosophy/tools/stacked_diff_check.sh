#!/usr/bin/env bash
# Legacy filename kept for discoverability; this migration is ONE book-scoped PR, not old independent-repo stacked PRs.
set -euo pipefail
cd "$(dirname "$0")/.."
exec ./tools/pr_preflight.sh "${1:-origin/main}"
