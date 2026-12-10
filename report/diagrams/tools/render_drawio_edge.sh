#!/usr/bin/env bash
# .drawio → PNG(2배 해상도, 흰 배경). Windows용.
# draw.io 데스크톱의 PNG 내보내기(-x -f png -s 2)는 결과가 약 2,000px를 넘으면
# 오른쪽·아래가 잘린다. 그래서 draw.io로 SVG(1배)를 만들고, Edge headless로
# 2배 배율 스크린샷을 찍는다.
# 사용: tools/render_drawio_edge.sh <출력 폴더> a.drawio [b.drawio ...]
set -euo pipefail
DRAWIO="${DRAWIO:-/c/Users/cih11/AppData/Local/Programs/draw.io/draw.io.exe}"
EDGE="${EDGE:-/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe}"
out="$1"; shift
work="$(mktemp -d)"
mkdir -p "$out"; out="$(cd "$out" && pwd)"
for f in "$@"; do
  name="$(basename "${f%.drawio}")"
  "$DRAWIO" -x -f svg -b 19 -o "$work/$name.svg" "$f" >/dev/null 2>&1
  read -r w h < <(grep -o 'viewBox="0 0 [0-9.]* [0-9.]*"' "$work/$name.svg" | head -1 | awk -F'[ "]' '{printf "%d %d\n", $4+0.999, $5+0.999}')
  printf '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fff;overflow:hidden}img{display:block}</style></head><body><img src="%s.svg"></body></html>' "$name" > "$work/$name.html"
  rm -f "$out/$name.png"
  # Edge headless가 가끔 끝나지 않으므로 시간 제한을 두고, PNG가 없으면 새 프로필로 다시 찍는다
  for try in 1 2 3; do
    timeout 120 "$EDGE" --headless=new --user-data-dir="$(cygpath -w "$work")\\edge-$name-$try" --no-first-run --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
      --window-size="$w,$h" --screenshot="$(cygpath -w "$out")\\$name.png" \
      "file:///$(cygpath -m "$work")/$name.html" >/dev/null 2>&1 || true
    [ -s "$out/$name.png" ] && break
  done
  if [ -s "$out/$name.png" ]; then echo "png: $out/$name.png (${w}x${h} x2)"; else echo "FAIL: $name"; fi
done
rm -rf "$work"
