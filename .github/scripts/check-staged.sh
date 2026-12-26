#!/usr/bin/env bash
# Run from the repository root. Inspect the index without printing matches.
set -eu

index_file=$(git rev-parse --git-path index)
if [ ! -f "$index_file" ] || [ ! -r "$index_file" ]; then
  echo "A readable Git index is required." >&2
  exit 1
fi

# Verify every staged blob object is readable before scanning.
# git grep can exit 1 (the same code as no-match) after printing "unable to read"
# on stderr when an indexed blob is missing or corrupt.
if ! staged_entries=$(git ls-files --stage); then
  echo "Unable to check the Git index." >&2
  exit 1
fi
while IFS=$' \t' read -r mode sha _rest; do
  [ -n "$mode" ] || continue
  if [ "$mode" != "160000" ]; then
    if ! git cat-file -e "$sha" 2>/dev/null; then
      echo "Unable to check the Git index." >&2
      exit 1
    fi
  fi
done <<< "$staged_entries"

run_grep() {
  local pattern="$1" message="$2" flag="$3" err status
  shift 3
  set +e
  err=$(git grep --cached "$flag" -q -E -e "$pattern" -- "$@" 2>&1 >/dev/null)
  status=$?
  set -e
  if [ "$status" -eq 0 ]; then
    echo "$message" >&2
    exit 1
  elif [ "$status" -ne 1 ] || [ -n "$err" ]; then
    echo "Unable to check the Git index." >&2
    exit 1
  fi
}

check_pattern() {
  local pattern="$1" message="$2"
  run_grep "$pattern" "$message" -I .
  # .gitattributes marks *.svg as binary; scan tracked SVG text explicitly.
  run_grep "$pattern" "$message" -a ':(glob)**/*.svg'
}

check_pattern '(ghp_[0-9a-zA-Z]{36}|sk-[0-9a-zA-Z]{48}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)' \
  'Potential secret in tracked text.'
check_pattern '^(<<<<<<<( |$)|>>>>>>>( |$)|\|\|\|\|\|\|\|( |$))' \
  'Merge conflict markers in tracked text.'
