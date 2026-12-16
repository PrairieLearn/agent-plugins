#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
out_dir="${repo_root}/dist"
zip_path="${out_dir}/prairielearn-openai-plugin.zip"

mkdir -p "${out_dir}"
rm -f "${zip_path}"

(
  cd "${repo_root}/plugins/openai"
  COPYFILE_DISABLE=1 zip -q -r -X "${zip_path}" . -x '*.DS_Store'
)

echo "Built ${zip_path}"
