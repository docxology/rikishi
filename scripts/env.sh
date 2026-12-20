#!/usr/bin/env bash
export RIKISHI_ROOT="${RIKISHI_ROOT:-$PWD}"
export RIKISHI_STORAGE_ROOT="${RIKISHI_STORAGE_ROOT:-}"
if [[ -z "$RIKISHI_STORAGE_ROOT" || "$RIKISHI_STORAGE_ROOT" != /* || "$RIKISHI_STORAGE_ROOT" == "/" ]] ||
   [[ "$(cd "$RIKISHI_STORAGE_ROOT" && pwd -P)" != "$RIKISHI_STORAGE_ROOT" ]] ||
   [[ "$(cd "$RIKISHI_ROOT" && pwd -P)/" != "$RIKISHI_STORAGE_ROOT/"* ]] ||
   ! mount | grep -Fq -- " on $RIKISHI_STORAGE_ROOT "; then
  printf '%s\n' 'Select the mounted external RIKISHI_STORAGE_ROOT containing this checkout.' >&2
  if [[ "${BASH_SOURCE:-}" != "$0" ]]; then return 1; else exit 1; fi
fi
export RIKISHI_CACHE_ROOT="${RIKISHI_CACHE_ROOT:-${RIKISHI_STORAGE_ROOT}/Local/caches/rikishi}"
export TMPDIR="${RIKISHI_CACHE_ROOT}/tmp"
export UV_CACHE_DIR="${RIKISHI_CACHE_ROOT}/uv"
export UV_PYTHON_INSTALL_DIR="${UV_PYTHON_INSTALL_DIR:-${RIKISHI_STORAGE_ROOT}/Local/runtimes/uv-python}"
export UV_LINK_MODE=copy
export MPLCONFIGDIR="${RIKISHI_CACHE_ROOT}/matplotlib"
export XDG_CACHE_HOME="${RIKISHI_CACHE_ROOT}/xdg"
# TeX Live otherwise writes user formats/configuration below the internal home.
# The installed TeX distribution and user package inputs remain read-only inputs.
export TEXMFVAR="${RIKISHI_CACHE_ROOT}/texlive/var"
export TEXMFCONFIG="${RIKISHI_CACHE_ROOT}/texlive/config"
export TEXMFCACHE="${RIKISHI_CACHE_ROOT}/texlive/cache"
mkdir -p "$TMPDIR" "$UV_CACHE_DIR" "$MPLCONFIGDIR" "$XDG_CACHE_HOME" \
  "$TEXMFVAR" "$TEXMFCONFIG" "$TEXMFCACHE"
