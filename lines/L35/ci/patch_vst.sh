#!/usr/bin/env bash
# One-token compatibility fix for viscosity_solns @ e34fe7e at our Mathlib (a7bad5ae).
# Mathlib changed ContinuousLinearMap.smulRightL to take two more explicit scalar arguments, which breaks one
# line of ViscositySolns/Analysis/SemiconvexJensen/Aleksandrov/Basic/Core/JetsAndFTC.lean. This script patches the fetched package in .lake (nothing is stored in this repository):
#   - it checks the sha256 of the file as fetched at the pin, and fails if it differs;
#   - it applies exactly one identifier change;
#   - it fails unless exactly one line changed, and prints the diff.
# Run from lines/L35 after the dependencies are fetched (lake env true / lake update).
set -euo pipefail
PKG=.lake/packages/viscosity_solns
FILE="$PKG/ViscositySolns/Analysis/SemiconvexJensen/Aleksandrov/Basic/Core/JetsAndFTC.lean"
EXPECTED=436f645b53c10816ad1011a334a464d3a41f81d60bb0268c8a08a060a9297e23
actual=$(sha256sum "$FILE" | cut -d' ' -f1)
if [ "$actual" != "$EXPECTED" ]; then
  echo "patch_vst: unexpected sha256 $actual for $FILE (expected $EXPECTED)"; exit 1
fi
cp "$FILE" /tmp/JetsAndFTC.orig
sed -i 's/(ContinuousLinearMap.smulRightL Real (Point n) Real/(ContinuousLinearMap.smulRightL Real Real Real (Point n) Real/' "$FILE"
changed=$(diff /tmp/JetsAndFTC.orig "$FILE" | grep -c '^>' || true)
diff /tmp/JetsAndFTC.orig "$FILE" || true
if [ "$changed" != "1" ]; then
  echo "patch_vst: expected exactly one changed line, got $changed"; exit 1
fi
echo "patch_vst: applied (1 line)"
