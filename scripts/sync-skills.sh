#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
pl_dir="${1:-${repo_root}/../PrairieLearn}"
src_skills="${pl_dir}/packages/course-agent-skills/skills"
dst_skills="${repo_root}/plugins/prairielearn/skills"

if [[ ! -d "${src_skills}" ]]; then
  echo "Error: could not find ${src_skills}" >&2
  echo "Usage: $0 [path/to/PrairieLearn]" >&2
  exit 1
fi

rm -rf "${dst_skills}"
mkdir -p "${dst_skills}"
cp -R "${src_skills}/." "${dst_skills}/"
find "${dst_skills}" -name '.DS_Store' -delete

echo "Synced skills from ${src_skills}"
