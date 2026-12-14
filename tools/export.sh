#!/usr/bin/env bash
# Regenerate PNG exports from the source SVGs. Requires rsvg-convert (brew install librsvg).
set -euo pipefail
cd "$(dirname "$0")/.."
for s in 1000 500; do rsvg-convert -w $s -h $s logo/svg/compositecode-avatar.svg -o logo/png/compositecode-avatar-$s.png; done
for s in 512 256 64 32 16; do rsvg-convert -w $s -h $s logo/svg/compositecode-logo.svg -o logo/png/compositecode-logo-$s.png; done
