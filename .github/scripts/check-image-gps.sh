#!/usr/bin/env bash
# Fail if any image under the given directories carries location metadata.
# Usage: check-image-gps.sh [dir...]   (default: docs/source)
set -euo pipefail

found=$(exiftool -q -q -r -i SYMLINKS \
    -ext jpg -ext jpeg -ext png -ext heic -ext tif -ext tiff -ext webp \
    -if '$GPSLatitude or $GPSLongitude or $GPSPosition' \
    -p '$Directory/$FileName' "${@:-docs/source}" || true)

if [ -n "$found" ]; then
    while IFS= read -r f; do
        echo "::error file=$f::$f contains GPS location data. Strip it with: exiftool -all= --icc_profile:all -tagsfromfile @ -Orientation \"$f\" (or enable the pre-commit hook: git config core.hooksPath .githooks)"
    done <<< "$found"
    exit 1
fi
echo "No location metadata found in images."
