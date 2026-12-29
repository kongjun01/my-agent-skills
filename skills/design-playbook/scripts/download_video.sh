#!/usr/bin/env bash
set -euo pipefail

# 用法：
#   ./download_video.sh "<视频链接或整段抖音分享口令>" [输出目录]
# 环境变量可选：
#   YTDLP_BROWSER=chrome|safari|edge|firefox|none  (默认自动识别：抖音优先 chrome，其他站点先免 cookie)

if [ $# -lt 1 ]; then
  echo "Usage: $0 \"<url-or-share-text>\" [output-dir]" >&2
  exit 1
fi

if ! command -v yt-dlp >/dev/null 2>&1; then
  echo "Error: yt-dlp not found. Install with: brew install yt-dlp" >&2
  exit 1
fi

RAW_INPUT="$1"
OUT_DIR="${2:-/tmp/design-playbook-videos}"
mkdir -p "${OUT_DIR}"

# 自动从整段抖音/小红书/B站分享口令中提取第一个 http(s) URL
URL="$(printf '%s' "${RAW_INPUT}" | grep -Eo 'https?://[^[:space:]"'"'"'<>]+' | head -n 1 || true)"
if [ -z "${URL}" ]; then
  echo "Error: No valid http(s) URL found in input." >&2
  exit 1
fi

BROWSER="${YTDLP_BROWSER:-auto}"
OUT_TEMPLATE="${OUT_DIR}/%(extractor_key)s_%(id)s.%(ext)s"

run_ytdlp() {
  local extra_args=("$@")
  yt-dlp \
    --no-playlist \
    -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b" \
    --merge-output-format mp4 \
    -o "${OUT_TEMPLATE}" \
    --print after_move:filepath \
    "${extra_args[@]}" \
    "${URL}"
}

# 抖音通常需要浏览器 Cookie 才能稳定解析
if [[ "${URL}" == *"douyin.com"* || "${URL}" == *"iesdouyin.com"* ]]; then
  if [ "${BROWSER}" = "none" ]; then
    run_ytdlp
  elif [ "${BROWSER}" != "auto" ]; then
    run_ytdlp --cookies-from-browser "${BROWSER}"
  else
    run_ytdlp --cookies-from-browser chrome \
      || run_ytdlp --cookies-from-browser safari \
      || run_ytdlp --cookies-from-browser edge \
      || run_ytdlp
  fi
else
  if [ "${BROWSER}" != "auto" ] && [ "${BROWSER}" != "none" ]; then
    run_ytdlp --cookies-from-browser "${BROWSER}"
  else
    run_ytdlp || run_ytdlp --cookies-from-browser chrome
  fi
fi
