# pityplanet escape.exe — 방향키 탐험형 (한/영)
- 단일 파일 `index.html`, 상대경로만 사용 → `escape/index.html` 로 배포. 기본 한국어, 우측 상단 버튼(EN/한국어) 또는 `?lang=en` 으로 전환 (선택은 브라우저에 저장).
- 조작: 방향키 이동 · Space/Enter 조사 · Esc 닫기. 모바일은 화면 방향패드.
- 방 5개: 부팅(쪽지·일기·터미널) → 테이프(조각 5개 줍기·순서) → 고리(고양이를 세어 다이얼 2212) → 신호(발판 밟기 3라운드) → 고양이 방.
- 고양이는 늘 따라다님. 말 걸기/쓰다듬기(+신뢰)/밀치기(-신뢰). 호기심 ◆는 숨은 물건 조사로 오름.
- 제한 12분, 힌트 -20초. 엔딩 7개: 첫 빛 / 느린 새벽 / 밤샘 근무 / 도둑 / 머무르기 / 행성의 뒷면(호기심 4 이상) / 일식(시간 초과).
- 엽서 PNG 저장, 본 엔딩·방명록은 localStorage(`pp_escape_v2`). 방명록 "보내기"는 GitHub issue 링크.
- 고양이 그림: `art/cat_<mood>.png` (dot, wide, happy, sleepy, sad, side) = pengpt 손그림이 자동 적용됨. 방 안의 작은 고양이/물건은 코드로 그린 픽셀.
- 번역: 소스 문장은 한국어, 영어는 index.html 안의 `EN` 사전. 문장을 고치면 사전도 같이 고칠 것.
- 글꼴: Miraero Normal © 2016 Damheo Lee, MIT License. 사이트 공용 `../fonts/MiraeroNormal.woff2`, 라이선스 전문 `../fonts/LICENSE-MiraeroNormal.txt`, 화면 하단에도 크레딧 표기. 손글씨가 아닌 글자는 모두 이 글꼴.
