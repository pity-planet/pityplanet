# 링크 점검 1차 (2026-12-13, 기준 커밋 15fff9e)

대상: https://pity-planet.github.io/pityplanet/ 라이브 사이트. 글·디자인은 고치지 않았다.

| 항목 | 결과 |
|---|---|
| 홈에서 따라간 HTML 페이지 60개 | 모두 200 |
| 그 페이지가 부르는 이미지·CSS·JS·PDF 등 72개 | 모두 200 |
| 빌드된 호·글 폴더 70개(issues/01~03) | 모두 200 |
| content/redirects.json 옛 주소 20개 | 모두 200이고 새 주소로 연결됨 (01/hyukoh-33 → 02/hyukoh-33 포함, 01/onstage-record와 02/onstage-record → 02/indie-distribution) |
| 공유 이미지(og:image, twitter:image) 54개 | 모두 200 |
| 존재하지 않는 주소 | 404 정상 응답 |
| 최근 빌드·배포 | 실패 0건 |

점검 방법: 홈에서 시작해 같은 사이트 안의 href·src를 모두 따라가 상태 코드를 확인했다. planet/ 아래 파일은 페이지가 직접 부르는 것만 확인했다.

범위 밖: 외부 사이트로 나가는 링크, 아직 배포되지 않은 커밋(배포는 푸시 후 1~2분 걸린다).
