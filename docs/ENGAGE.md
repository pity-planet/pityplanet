# 공유·저장·좋아요·댓글

글 페이지 머리(byline 아래)와 끝에 버튼 줄이 있다. 코드는 `tools/magazine/engage.py`(마크업·CSS·JS), 설정은 `tools/magazine/engage.json`.

| 기능 | 어떻게 돌아가나 | 따로 할 일 |
|---|---|---|
| 링크 복사, 공유(휴대폰 공유창) | 브라우저 기능. 주소는 항상 engage.json의 `base` | 없음 |
| X, Facebook, Threads | 공유 주소로 새 창 열기 | 없음 |
| 카카오톡 | `kakao_key`가 있으면 카카오 SDK 카드 공유, 없으면 휴대폰은 공유창, PC는 링크 복사 | 카카오 개발자 앱 만들고 JavaScript 키를 `kakao_key`에 넣고, 앱 플랫폼 > Web에 `https://webwobble.kr` 등록 |
| 저장 | 이 브라우저(localStorage `ww_saved`)에 저장, 목록은 `/saved/` | 없음 |
| 좋아요 | 누른 표시는 이 브라우저에 저장. 전체 숫자는 `likes_api`가 있어야 보임 | 아래 Cloudflare Worker |
| 댓글 | giscus(GitHub Discussions). 설치 전에는 댓글 영역이 나오지 않음 | 아래 giscus |

## 좋아요 숫자: Cloudflare Worker (무료)

1. dash.cloudflare.com 에서 무료 계정으로 로그인.
2. Workers & Pages > KV > Create a namespace, 이름 `webwobble-likes`.
3. Workers & Pages > Create > Create Worker, 이름 `webwobble-likes`, Deploy 후 Edit code에서 `tools/engage/likes-worker.js` 내용을 통째로 붙여 넣고 Deploy.
4. Worker > Settings > Bindings > Add > KV namespace, Variable name `LIKES`, 방금 만든 namespace 선택.
5. Worker 주소(`https://webwobble-likes.<계정>.workers.dev`)를 `engage.json`의 `likes_api`에 넣고 푸시.

저장하는 것은 글마다 숫자 하나뿐이다. 이름, 계정, IP는 저장하지 않는다. 대신 주소를 아는 사람이 직접 요청을 보내 숫자를 올릴 수는 있다. 소규모 매거진에서는 감수할 만한 수준이라 판단했고, 문제가 되면 Cloudflare 속도 제한 규칙을 붙인다.

## 댓글: giscus

giscus는 공개 저장소에만 붙는다. 원고 저장소(pityplanet)가 비공개이므로 댓글은 사이트 저장소 `pity-planet/webwobble`에 붙인다. `giscus.json`의 `repo`와 `repo_id`도 그 저장소 값으로 바꾼다.

1. `pity-planet/webwobble` 저장소 Settings에서 Discussions를 켠다.
2. https://github.com/apps/giscus 에서 Install > Only select repositories > `pity-planet/webwobble`.
3. 설치 뒤 `https://giscus.app/api/discussions/categories?repo=pity-planet/webwobble` 에서 카테고리 id를 읽어 `tools/magazine/giscus.json`의 `category`, `category_id`에 넣는다(Announcements 유형 권장).
4. 빌드하면 글 끝에 "댓글 열기" 버튼이 생기고, 버튼 줄에도 "댓글"이 나온다. 댓글을 쓰려면 독자가 GitHub 계정으로 로그인해야 한다.
