#!/usr/bin/env bash
# 烬火文档站一键发布
#   构建 → 提交推送 → 等 Pages 生效 → 分批推 IndexNow
#
# 用法：
#   ./publish.sh              只推本次改动的页面
#   ./publish.sh --all        强制推全站
#   ./publish.sh --build-only 只构建，不提交不推送
set -euo pipefail
cd "$(dirname "$0")"

PUSH_ALL=0
BUILD_ONLY=0
for a in "$@"; do
  case "$a" in
    --all) PUSH_ALL=1 ;;
    --build-only) BUILD_ONLY=1 ;;
    *) echo "未知参数: $a"; exit 2 ;;
  esac
done

echo "▶ 1/4 构建"
python build.py

if [ "$BUILD_ONLY" = "1" ]; then
  echo "已完成构建（--build-only，不提交）"
  exit 0
fi

# 先记录本次改动的 html，后面只推这些（避免每次全站刷，触发 429）
CHANGED_HTML=$(git status --porcelain | awk '{print $NF}' | grep '\.html$' || true)

echo "▶ 2/4 提交并推送"
git add -A
if git diff --cached --quiet; then
  echo "  没有文件变化"
else
  git commit -q -m "docs: $(date +%F) 更新文档"
  git push origin main
fi

echo "▶ 3/4 等 GitHub Pages 生效（55s）"
sleep 55

echo "▶ 4/4 推送 IndexNow"
CHANGED_HTML="$CHANGED_HTML" PUSH_ALL="$PUSH_ALL" python - <<'PY'
import json, os, re, time, urllib.request, urllib.error

HOST = "151shi23.github.io"
KEY = "91c55f5e1afc4d0ca2eab8e3ab48b433"
PREFIX = "https://151shi23.github.io/AshenFlameFoundry-Docs/"
KEYLOC = PREFIX + KEY + ".txt"

# 全站 URL 从构建产物 sitemap 取，保证和线上一致
all_urls = re.findall(r"<loc>([^<]+)</loc>",
                      open("sitemap.xml", encoding="utf-8").read())

push_all = os.environ.get("PUSH_ALL") == "1"
changed = [x.strip() for x in os.environ.get("CHANGED_HTML", "").splitlines() if x.strip()]
changed_urls = [PREFIX + p for p in changed]

if push_all or not changed_urls:
    urls, mode = all_urls, "全站"
else:
    urls, mode = changed_urls, "仅变更页"

print("  待推送 %d 条（%s）" % (len(urls), mode))
ok = 0
for i in range(0, len(urls), 25):
    chunk = urls[i:i + 25]
    body = {"host": HOST, "key": KEY, "keyLocation": KEYLOC, "urlList": chunk}
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        code = urllib.request.urlopen(req, timeout=40).status
        if code == 200:
            ok += len(chunk)
        print("  batch %3d-%3d  HTTP %s" % (i, i + len(chunk) - 1, code))
    except urllib.error.HTTPError as e:
        print("  batch %3d-%3d  HTTP %s %s" % (i, i + len(chunk) - 1, e.code, e.read()[:120]))
    time.sleep(3)

print("  IndexNow 成功 %d / %d" % (ok, len(urls)))
PY

echo "✅ 发布完成"
