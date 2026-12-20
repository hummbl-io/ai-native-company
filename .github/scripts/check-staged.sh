#!/usr/bin/env bash
# Run from the repository root. Inspect the index without printing matches.
set -eu

check_pattern() {
  local pattern="$1" message="$2" status
  if git grep --cached -I -q -E -e "$pattern" -- .; then
    echo "$message" >&2
    exit 1
  else
    status=$?
    if [ "$status" -ne 1 ]; then
      echo "Unable to check the Git index." >&2
      exit "$status"
    fi
  fi
}

check_pattern '(ghp_[0-9a-zA-Z]{36}|sk-[0-9a-zA-Z]{48}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)' \
  'Potential secret in tracked text.'
check_pattern '^(<<<<<<<|=======|>>>>>>>)' 'Merge conflict markers in tracked text.'
