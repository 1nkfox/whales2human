#!/bin/sh
# Copies the published tables of #2389 at a fixed commit into a folder outside the repository, and checks them.
#   sh fetch.sh DATA
set -e
C=36414cc206ad0c36cfb5318c5f2c656f2c5220c7
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$1/who" "$1/aeon"
for f in $(awk '{print $2}' "$here/inputs.sha256"); do
  curl -sSf -o "$1/$f" "https://raw.githubusercontent.com/DenisSergeevitch/whales2human/$C/experiments/$f"
done
cd "$1" && sha256sum -c "$here/inputs.sha256"
