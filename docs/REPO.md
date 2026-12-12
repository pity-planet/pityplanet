# 저장소 안내

여러 부서가 같은 main에 바로 커밋한다. 아래 규칙만 지키면 충돌이 거의 없다.

## 폴더와 담당

| 경로 | 내용 | 담당 |
|---|---|---|
| content/ | 글 원고, 호 정보 | 필자, 편집 데스크, 기고 데스크 |
| tools/magazine/ | 빌드 스크립트, CSS, 폰트 원본, 인쇄 PDF 스크립트 | 제작, 아트 디렉션 |
| tools/opening/ | 오프닝 효과 도구 | 제작 |
| brand/ | 로고·브랜드 파일 | 브랜드 디렉터, 아트 디렉션 |
| admin/ | 관리자 페이지 | 제작 |
| opening/ | 오프닝 페이지 | 제작 |
| planet/ | pityplanet 사이트(패밀리 사이트) | 해당 프로젝트 스레드만 |
| .github/, docs/, .gitignore | 워크플로, 문서, 저장소 설정 | GitHub 관리자 |

생성물은 손으로 고치지 않는다: index.html, issues/, about/, 404.html, mag/, print/. 고치려면 content/ 나 tools/magazine/ 를 고친다. 이 파일들은 build 봇이 덮어쓴다.

## 작업 순서

1. 작업 시작 전에 `git pull --rebase origin main`.
2. 자기 폴더의 파일만 고친다. 남의 폴더는 담당 스레드에 요청한다.
3. 작게 자주 커밋한다. 푸시 직전에 한 번 더 `git pull --rebase origin main`.
4. 푸시가 거부되면 pull --rebase 후 다시 푸시한다. force push는 쓰지 않는다.
5. 생성물과 소스를 한 커밋에 섞지 않는다.

## 커밋 메시지

`영역: 한 줄 요약` 형식. 영역은 content, brand, print, admin, opening, build, repo 중 하나. 예: `content: 1호 03 제목·리드 수정`, `repo: 워크플로 정리`. 봇 커밋은 `build: ...`.

## 자동 빌드

- build-magazine: content/** 또는 tools/magazine/** 가 main에 푸시되면 build.py를 돌려 사이트를 다시 만들고 봇이 커밋한다. 푸시 후 1~2분 뒤 main이 한 번 더 앞선다. 그래서 pull을 자주 한다.
- build-print: 인쇄 PDF(약 10MB 두 개)는 빌드 때마다 새 파일로 쌓이므로 글 푸시마다 만들지 않는다. 수동 실행(Actions 탭), print.py 수정, 매일 03:00(KST)에 만든다. 인쇄본을 바로 확인하려면 수동 실행.
- 두 작업은 같은 대기열(concurrency main-writes)을 쓴다. 동시에 main에 쓰지 않고, 대기 중인 실행은 최신 하나만 남는다. 취소(cancelled)로 보이는 실행은 그래서 생긴 것이고 실패가 아니다.

## 큰 파일

- 한 파일 10MB 이하로 유지한다. 인쇄용 고해상도 이미지는 필요한 크기까지만 줄여 올린다.
- 영상(mp4)과 PDF는 같은 이름으로 덮어쓸 때마다 저장소가 커진다(지금 .git 약 185MB). 수정이 잦은 큰 파일은 파일명에 버전을 붙이지 말고, 확정된 뒤에 올린다.
- 임시 파일, .DS_Store, __pycache__는 .gitignore가 막는다.

## 하지 않는 것

force push, 히스토리 재작성, 다른 사람 브랜치 삭제.
