#!/usr/bin/env bash
# Construit Suite-DUO-macOS-<Nom>.pkg sur une machine macOS (GitHub Actions)
# Usage : tools/suite/build_mac.sh <mac-arm|mac-x64> <arm64|x86_64> <AppleSilicon|Intel>
set -euo pipefail
TARGET=$1; ARCH=$2; NAME=$3
D="dl/$TARGET"
python3 tools/suite/fetch.py download "$TARGET" "$D"
mkdir -p "$D/comps" out
python3 - "$D" <<'PY' > "$D/list.txt"
import json, sys
for a in json.load(open(sys.argv[1] + '/manifest.json')):
    print(a['id'], a['ver'], a['file'])
PY
while read -r id ver file; do
  stage="$D/stage/$id"; rm -rf "$stage" "$D/x"; mkdir -p "$stage" "$D/x"
  case "$file" in
    *.zip) ditto -x -k "$D/$file" "$D/x" ;;
    *.dmg) mnt=$(mktemp -d); hdiutil attach -nobrowse -readonly -mountpoint "$mnt" "$D/$file" >/dev/null; cp -R "$mnt"/*.app "$D/x/"; hdiutil detach "$mnt" >/dev/null ;;
  esac
  app=$(find "$D/x" -maxdepth 3 -name '*.app' -type d -prune | head -n1)
  [ -z "$app" ] && { echo "::warning::$id : aucune application .app trouvée"; continue; }
  mv "$app" "$stage/"
  xattr -cr "$stage" || true
  pkgbuild --analyze --root "$stage" "$D/$id.plist"
  /usr/libexec/PlistBuddy -c "Set :0:BundleIsRelocatable false" "$D/$id.plist"
  pkgbuild --root "$stage" --component-plist "$D/$id.plist" --install-location /Applications \
    --identifier "io.github.deltapassion.suite.$id" --version "$ver" "$D/comps/$id.pkg"
  echo "  ✔ $id $ver"
done < "$D/list.txt"
python3 tools/suite/mac.py "$D" "$ARCH"
productbuild --distribution "$D/distribution.xml" --resources "$D/res" --package-path "$D/comps" "out/Suite-DUO-macOS-$NAME.pkg"
ls -la out
