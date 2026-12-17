#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
out_dir="${repo_root}/dist"
zip_path="${out_dir}/prairielearn-openai-plugin.zip"

mkdir -p "${out_dir}"
rm -f "${zip_path}"

(
  cd "${repo_root}"
  COPYFILE_DISABLE=1 zip -q -r -X "${zip_path}" plugin.json mcp.json icon.png skills -x '*.DS_Store'
)

echo "Built ${zip_path}"
