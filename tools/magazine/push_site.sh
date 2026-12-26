#!/usr/bin/env bash
# 고른 사이트 폴더를 공개 저장소 main에 커밋 하나로 덮어쓴다. 달라진 것이 없으면 보내지 않는다.
# 쓰는 법: SITE_TOKEN=... push_site.sh <사이트 폴더> <저장소 주소>
set -euo pipefail
cd "$1"
url=$2
if [ -n "${SITE_TOKEN:-}" ]; then
  auth=$(printf 'x-access-token:%s' "$SITE_TOKEN" | base64 -w0)
  echo "::add-mask::$auth"
  export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=http.https://github.com/.extraheader GIT_CONFIG_VALUE_0="Authorization: Basic $auth"
fi
git init -q -b main
git config user.name "webwobble-build"
git config user.email "actions@users.noreply.github.com"
git remote add origin "$url"
git add -A
tree=$(git write-tree)
# 지난 커밋의 목록만 받아 두면 달라진 파일만 올라간다
old=
if git ls-remote --exit-code origin refs/heads/main >/dev/null; then
  git fetch -q --depth 1 --filter=blob:none origin main
  old=$(git rev-parse FETCH_HEAD)
  # 부모 없는 커밋끼리는 git이 겹치는 파일을 못 알아보고 전부 다시 보낸다.
  # 얕은 저장소로 표시하면 지난 커밋의 파일을 빼고 보낸다(300MB → 바뀐 만큼).
  echo "$old" > "$(git rev-parse --git-dir)/shallow"
  if [ "$(git rev-parse "$old^{tree}")" = "$tree" ]; then echo "no changes"; exit 0; fi
fi
new=$(git commit-tree "$tree" -m "site: webwobble.kr")
git push --force-with-lease="refs/heads/main:$old" origin "$new:refs/heads/main"
