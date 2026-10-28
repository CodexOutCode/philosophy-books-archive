#!/usr/bin/env bash
# Read-only preflight; never pushes, merges, or changes refs.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/validate_repo.py
python3 -m unittest discover -s tools -p 'test_*.py' -v
book_root="$(pwd)"
if [[ "$book_root" != *"/books/russell-history-of-western-philosophy" ]]; then echo 'STOP: wrong book directory' >&2; exit 3; fi
repo_root="$(git rev-parse --show-toplevel)"
if [[ "$(realpath "$book_root/../..")" != "$repo_root" ]]; then echo 'STOP: repository root mismatch' >&2; exit 3; fi
branch="$(git branch --show-current)"
if [[ -z "$branch" || "$branch" == main || "$branch" == master ]]; then echo 'STOP: research branch required' >&2; exit 3; fi
remote="$(git remote get-url origin 2>/dev/null || true)"
if [[ "$remote" != *"Urizums/edit-Philosophy-book-adaptation"* ]]; then echo "STOP: unexpected origin $remote" >&2; exit 3; fi
if [[ -n "$(git status --porcelain --untracked-files=all)" ]]; then echo 'STOP: dirty worktree' >&2; exit 3; fi
base="${1:-origin/main}"
if ! git rev-parse --verify "$base^{commit}" >/dev/null 2>&1; then echo 'STOP: fetch the chosen main base' >&2; exit 3; fi
while IFS= read -r changed; do
  case "$changed" in books/russell-history-of-western-philosophy/*) ;; *) echo "STOP: out-of-scope path: $changed" >&2; exit 3;; esac
done < <(git diff --name-only "$base...HEAD")
git diff --check "$base...HEAD"
echo 'PASS: scope and local checks; remote PR/CI/merge still need separate verification'
