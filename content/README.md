# .webwobble 콘텐츠 폴더

이 폴더의 글이 매거진 페이지가 된다. 아래 순서로 넣으면 된다. (`_`로 시작하는 폴더는 게시되지 않는다)

```
content/issues/01/
  issue.md            호 정보 (제목, 주제어, 표지 색, 소개)
  01-first-article.md 글 (앞 숫자가 순서, 뒤 이름이 주소)
  02-second.md
  cover.jpg           사진은 같은 폴더에 두고 글에서 파일 이름으로 부른다
```

빌드: `pip install markdown fonttools brotli` 후 `python3 tools/magazine/build.py`

## issue.md

```
---
title_en: Issue title
title_ko: 호 제목
theme_en: Theme
theme_ko: 주제
date: 2026.12
date_full_en: December 2026
date_full_ko: 2026년 12월
color: #EB4A2D          표지 색 (생략하면 토마토색)
cover_text: light       표지 글자색 light 또는 dark
cover_image: cover.jpg  표지에 넣을 사진 (생략 가능)
lede_en: One or two sentences on the issue.
lede_ko: 이 호를 설명하는 한두 문장.
desc_en: Short description for the issue list.
desc_ko: 호 목록에 들어갈 짧은 설명.
---
```

## 글 파일 (01-slug.md)

요약(`summary_ko`)은 모든 글에 필수다. 글 맨 위 첫 블록으로 보인다. 없으면 빌드가 경고를 낸다.


```
---
title_en: Article title
title_ko: 글 제목
dek_en: One-line summary.
dek_ko: 한 줄 요약.
tag_en: Essay
tag_ko: 에세이
author: Name
summary_ko: 요약. 모든 글에 필수다. 문제, 방법, 결론 순서로 서너 문장을 한 단락에 쓴다.
summary_en: Summary in English (optional).
date: 2026-12-11
image: photo.jpg        글 맨 위 큰 사진 (생략 가능)
---
=== en
English text in markdown.

=== ko
한국어 본문. 한다체로 쓴다.
```

본문은 markdown이다. `## 소제목`, `> 인용`, `![설명](photo.jpg)`, 목록, 링크를 쓸 수 있다.
