---
title_en: How Short Video and Memes Spread and Fade
title_ko: [분석] 그 밈, 어디서 와서 어디로 갔나
dek_en: The feed, the habit of imitation, the jump to music, and where AI video and regulation stand at the end of 2026.
dek_ko: 숏폼 이용 플랫폼 1위인 유튜브 쇼츠(93.4%)의 피드에서 밈이 추천과 모방과 재가공을 거쳐 음원으로 옮겨 가는 과정을 따진다.
cover_en: YouTube Shorts leads Korean short-form use at 93.4%
cover_ko: 숏폼 이용 플랫폼 1위는 유튜브 쇼츠로, 93.4%다
tag_en: Research
tag_ko: 연구
section: 연구
kind: article
topic: 인터넷문화
category_ko: 인터넷문화
category_en: Internet Culture
order: 7
author: 에디터 @yhk
summary_ko: 2026년 로이터저널리즘연구소 조사에서 소셜미디어와 동영상 네트워크가 처음으로 온라인 뉴스의 가장 큰 관문이 되었고, 한국의 숏폼 이용 플랫폼은 유튜브 쇼츠가 93.4%로 가장 높다. 이 연구는 숏폼 피드에서 밈이 퍼지고 사라지는 과정을 추천, 모방, 재가공, 음원 전이의 순서로 읽는다. 가짜 계정 감사와 밈 수명 연구를 근거로 보면, 추천은 낯선 영상을 일부러 섞고, 앱의 설계는 같은 소리와 형식을 따라 하기 쉽게 만든다. 밈의 수명은 한정된 주의를 두고 벌이는 경쟁 때문에 짧아지고, 숏폼에서 곡으로 옮겨 가는 효과는 소수의 곡에 쏠린다. 2025~2026년에는 AI가 밈의 제작 비용을 낮추어 슬롭이 올해의 단어가 되었고, 유럽연합과 호주, 한국은 추천과 무한 스크롤 같은 설계 자체를 규제 대상으로 올렸다. 틱톡 안에서 밈의 수명을 직접 잰 연구가 드물다는 한계가 있어, 한국 이용자를 대상으로 한 추천 감사와 수명 측정을 다음 과제로 남긴다.
summary_en: In 2026 the Reuters Institute found that social and video networks had, for the first time, become the largest online gateway to news, and in Korea YouTube Shorts leads short-form use at 93.4%. This study reads how memes spread and fade in short-video feeds in four steps: recommendation, imitation, re-editing, and the move into music. Audits with sock-puppet accounts and studies of meme lifespans suggest that recommenders deliberately mix in unfamiliar videos, that app design makes copying the same sound and format easy, that meme lifespans are moving toward shorter spans under competition for limited attention, and that the lift from short video to a song concentrates in a few songs. In 2025 and 2026 AI cut the cost of making memes and "slop" became a word of the year, while the European Union, Australia and Korea began to treat design features such as recommendation and infinite scroll as objects of regulation. Few studies measure meme lifespans inside TikTok itself, so audits of recommendation for Korean users and direct lifespan measurement are left as next tasks.
tags: 숏폼 / short-form video / ショート動画 / vidéo courte / 밈 / meme / ミーム / mème / 챌린지 / challenge / チャレンジ / défi / 추천 피드 / recommendation feed / おすすめフィード / flux de recommandation / 알고리즘 감사 / algorithm audit / アルゴリズム監査 / audit d'algorithme / 리믹스 / remix / リミックス / remix / 음원 전이 / spillover to music / 音楽への波及 / retombées sur la musique / AI 슬롭 / AI slop / AIスロップ / bouillie d'IA
date: 2026-12-12
---
=== ko
<p class="kw"><span>주제어</span> 숏폼, 밈, 챌린지, 추천 피드, 알고리즘 감사, 리믹스, 음원 전이, 밈의 수명, AI 생성 영상, 청소년 보호 규제</p>

## Ⅰ. 서론

### 1. 문제 제기

2026년 6월에 나온 로이터저널리즘연구소(Reuters Institute for the Study of Journalism, 이하 로이터연구소)의 『디지털 뉴스 리포트 2026』에서 소셜미디어와 동영상 네트워크가 처음으로 온라인 뉴스의 가장 큰 관문이 되었다. 48개 시장 9만 7,520명을 조사했더니 뉴스를 얻는 길로 이 네트워크를 꼽은 사람이 54%로, 뉴스 사이트·앱(51%)을 앞섰다. TV는 52%였다.[^1] 온라인 뉴스 영상을 매주 보는 사람은 77%였다. 같은 연구소의 2025년 보고서에서는 소셜 영상으로 뉴스를 매주 본다는 비율이 2020년 52%에서 65%로 올라 있었다.[^2]

한국도 다르지 않다. 문화체육관광부와 한국콘텐츠진흥원(이하 콘진원)이 전국 10세 이상 6,554명을 면접 조사한 『2025 콘텐츠 이용행태 조사』에서 숏폼을 본다는 응답은 58.6%였고, 이용 플랫폼으로는 유튜브 쇼츠가 93.4%로 가장 많이 꼽혔다.[^3][^4] 이 글에서 숏폼은 길이가 1분 안팎인 세로형 영상을 말한다.

이용이 커지는 사이 짧은 영상이 실어 나르는 문화, 곧 밈의 성격도 바뀌었다. 옥스퍼드대학교출판부는 2024년 올해의 단어로 '브레인 롯(brain rot)'을 골랐다. 질 낮은 온라인 콘텐츠를 많이 보아 정신 상태가 나빠진다는 뜻으로, 사용 빈도가 2023년에서 2024년 사이 230% 늘었다고 한다.[^5] 2025년에는 메리엄웹스터 사전이 '슬롭(slop)'을 골랐다. 인공지능(AI)으로 대량 생산한 저품질 디지털 콘텐츠를 가리키는 말이다.[^6]

2025년 12월부터 2026년 12월까지 열두 달 사이에는 이 흐름의 설계 자체를 겨냥한 일들이 이어졌다. 호주가 2025년 12월 10일 16세 미만의 소셜미디어 계정 보유를 금지했고, 2026년 1월에는 틱톡의 미국 사업이 새 합작법인으로 넘어가며 추천 알고리즘을 미국 이용자 자료로 다시 학습시키기로 했다. 2월에는 유럽연합 집행위원회(이하 집행위)가 틱톡의 무한 스크롤과 자동 재생을 중독 설계로 보고 예비 판단을 내놓았다. 3월에는 OpenAI가 AI 영상 앱 소라(Sora)를 접었다. 한국에서는 7월 대통령 업무보고 이후 청소년 소셜미디어 규제안이 오르내렸고, 12월 2일에는 여당 의원 다섯 명이 입법을 촉구했다.

그래서 지금 물어야 한다. 짧은 영상 한 편은 어떤 길로 낯선 사람 수백만 명의 화면에 닿고, 그 가운데 어떤 것은 따라 하기와 변주를 거쳐 밈이 되며, 얼마 지나지 않아 사라지는가. 그 길의 어느 대목을 지금 사람들이 바꾸려 하는가.

### 2. 연구 질문

중심 질문은 다음과 같다.

> [질문] 숏폼 피드에서 밈은 어떤 구조로 퍼지고 사라지며, 2025~2026년의 AI 생성물과 규제는 그 구조를 어떻게 바꾸고 있는가?

이를 세 개의 세부 질문으로 나눈다.

1. 추천 피드와 플랫폼 설계는 어떤 방식으로 영상을 고르고 모방을 부추기는가?
2. 밈의 수명은 얼마나 짧아졌고, 숏폼의 인기는 음원 같은 다른 시장으로 어떻게 옮겨 가는가?
3. AI가 만든 영상은 이 유통에 무엇을 더했고, 각국의 규제는 어느 대목을 겨냥하는가?

Ⅱ장에서 개념을 정리하고 Ⅲ장에서 이용 현황을 본다. Ⅳ장은 추천과 모방의 구조를, Ⅴ장은 밈의 수명을, Ⅵ장은 음원과 상품으로의 전이를 다룬다. Ⅶ장은 AI가 만든 밈, Ⅷ장은 2026년 말 현재의 쟁점이며 Ⅸ장에서 전망을 적는다.

### 3. 연구 방법과 범위

이 연구는 문헌 연구다. 이론의 틀은 세 갈래의 학술 문헌에서 가져온다. 밈과 틱톡의 모방 문화를 다룬 인문·사회과학 연구,[^7][^8][^9] 추천 알고리즘을 가짜 계정으로 실험해 본 감사 연구,[^10][^11][^12] 밈의 수명과 집단적 주의를 모형과 자료로 푼 연구다.[^13][^14][^15]

경험 자료는 공식 통계와 기관 보고서, 플랫폼의 공개 문서, 정부와 국회 문서를 다룬 보도다. 이용 현황은 로이터연구소와 퓨리서치센터(Pew Research Center), 콘진원의 조사에서, 규제는 유럽연합 집행위원회의 보도자료와 한국 정부·국회의 발표를 다룬 기사에서 가져왔다. 보도로만 닿은 수치는 각주에 보도 매체를 밝혔다.

한계는 세 가지다. 첫째, 플랫폼 안의 조회·추천 기록은 공개되지 않는다. 그래서 추천 알고리즘의 동작은 바깥에서 계정을 만들어 관찰한 감사 연구에 기대어 읽는다. 둘째, 숏폼의 정의와 조사 문항이 기관마다 달라 수치를 서로 바로 견줄 수 없다. 셋째, 틱톡을 다룬 학술 연구 가운데는 미국과 영어권 이용자를 대상으로 한 것이 많아 한국 이용자에게 그대로 옮기기 어렵다. 밈의 수명처럼 틱톡 안의 길이를 직접 잰 연구가 드문 주제는 레딧과 트위터 같은 다른 플랫폼의 연구를 빌려 구조를 읽고, 그 사실을 본문에 밝힌다.

## Ⅱ. 개념과 선행 연구

> [질문] 밈, 숏폼, 추천 피드는 학계에서 어떤 개념으로 다뤄져 왔는가?

### 1. 밈

밈(meme)이라는 말은 리처드 도킨스가 1976년 『이기적 유전자』에서 만들었다. 유전자가 몸에서 몸으로 복제되듯 노래 한 소절, 유행하는 말투, 옷 입는 방식이 사람의 머리에서 머리로 복제된다고 보고 그 단위에 이름을 붙였다.[^16] 이 단어가 인터넷에서 새 쓰임을 얻었다. 리모어 시프먼(Limor Shifman)은 디지털 밈을 서로 닮은 여러 변형의 묶음으로 보자고 했고, 한 밈을 이루는 요소를 내용, 형식, 태도의 세 차원으로 나누어 분석하는 틀을 제안했다.[^7] 내용은 무엇을 말하는가, 형식은 어떻게 만들어졌는가, 태도는 만든 사람이 그 내용과 어떤 거리를 두는가를 가리킨다. 이 틀을 따르면 어떤 영상이 밈인지는 따라 만든 다른 영상들과의 관계로 정해진다.

<aside class="term"><b>밈</b> 사람들이 서로 따라 하고 바꿔 가며 퍼뜨리는 문화의 단위. 한 편의 영상보다는 그 영상을 닮은 수많은 변형이 만드는 흐름을 가리킨다. 챌린지 춤, 유행하는 효과음, 같은 틀에 말만 바꿔 넣는 자막 영상이 모두 해당한다.</aside>

### 2. 숏폼과 챌린지

숏폼은 1분 이내의 짧은 영상을 말한다.[^17] 정재엽(Chung Jae-Yup)은 2025년 한국의 숏폼 산업을 살핀 논문에서 모바일 기술, 5G와 AI의 발달, 창작자 경제의 성장을 숏폼의 성장 배경으로 짚었고, 같은 논문에서 MZ세대의 소비가 숏폼으로 옮겨 가며 주의력 저하와 콘텐츠 피로가 함께 나타난다고 정리했다.[^17]

숏폼과 밈의 관계는 국내 연구가 이미 다루었다. 조세진과 한혜원은 2024년 논문에서 숏폼을 원본을 따라 하고 복제하고 바꾸는 과정을 거쳐 디지털 밈이 되는 영상으로 정의하고, 해시태그가 이 과정을 돌리는 자체 생산 체계로 작동한다고 분석했다.[^18] 챌린지는 이 모방을 일부러 부추기는 형식이다. 누군가 정해 놓은 동작이나 자막, 소리의 틀에 이용자가 자기 얼굴과 장소를 넣어 다시 찍는다.

디애나 줄리(Diana Zulli)와 데이비드 줄리(David James Zulli)는 이 구조를 한 걸음 더 밀고 나갔다. 두 사람은 틱톡이 가입 화면과 기본 첫 화면, 아이콘과 영상 편집 기능, 이용자와 영상이 따르는 제작 규범에서 모방과 복제를 부추기도록 설계되어 있다고 보았다. 이런 설계가 만드는 새로운 연결 방식을 '모방 공중(imitation publics)'이라 불렀다.[^8] 모방 공중은 서로 의견을 나누며 모이는 공중과 달리, 같은 형식을 따라 하는 행동으로 모인다. 이 글에서 숏폼 유통을 읽는 중심 개념이 이것이다.

### 3. 추천 피드

추천 알고리즘은 이용자가 남긴 행동 기록을 보고 다음에 보여 줄 영상을 고르는 계산 규칙이다. 숏폼 앱은 첫 화면부터 이 규칙이 고른 영상을 한 편씩 띄운다. 이용자는 팔로하지 않은 사람의 영상도 같은 화면에서 만난다.

틱톡은 2020년 6월 '포유(For You)' 피드의 추천 원리를 공개했다. 이용자가 한 행동, 곧 좋아요와 공유, 팔로, 댓글, 직접 올린 영상이 첫째 신호이고, 영상에 달린 자막과 소리와 해시태그가 둘째이며, 언어와 국가와 기기 같은 설정이 셋째로 더해진다. 긴 영상을 끝까지 보는 행동처럼 강한 신호가 약한 신호보다 무겁게 반영된다고 한다. 같은 소리나 같은 창작자의 영상이 연달아 나오지 않게 하고, 이용자가 밝힌 관심사 밖의 영상도 일부러 섞는다고 설명한다. 팔로워 수는 추천의 직접 요인이 아니라고 밝혔다.[^19]

피드의 중심이 친구와 구독 관계에서 알고리즘의 판단으로 옮겨 가면 이용자가 자신을 드러내는 방식도 달라진다. 아파르나 반다리(Aparajita Bhandari)와 사라 비모(Sara Bimo)는 틱톡 앱 둘러보기와 14명 인터뷰에서 이용자들이 알고리즘을 의식하고, 맥락 없이 낱개로 소비되는 콘텐츠를 만들고, 여러 플랫폼에 걸쳐 자신을 만든다는 세 주제를 찾아 '알고리즘화된 자아'라는 개념을 내놓았다.[^20] 숏폼의 유통을 읽을 때 영상을 올리는 사람과 알고리즘과 보는 사람을 따로 떼어 놓을 수 없는 까닭이다.

## Ⅲ. 이용 현황

> [질문] 한국과 해외 이용자는 어느 플랫폼에서 숏폼을 얼마나 보는가?

### 1. 한국

콘진원 조사에서 숏폼 이용자가 가장 많이 쓰는 플랫폼은 유튜브 쇼츠다. 이용률은 쇼츠가 93.4%였고, 인스타그램 릴스가 30.9%, 틱톡이 21.1%, 네이버 클립이 6.7%였다. 합이 100%를 넘으므로 복수 응답이다.[^4] 숏폼 연구의 상당수가 틱톡을 중심에 두는 것과 달리 한국에서 가장 널리 쓰이는 플랫폼은 유튜브 쇼츠다. 한국에서 밈이 퍼지는 길도 상당 부분 쇼츠를 지날 것이다.

<figure class="chart" id="fig1">
<figcaption><b>그림 1</b> 한국 숏폼 이용 플랫폼별 이용률 (%)</figcaption>
<div class="bars" role="img" aria-label="유튜브 쇼츠 93.4, 인스타그램 릴스 30.9, 틱톡 21.1, 네이버 클립 6.7">
<div class="br hi"><span class="bl">유튜브 쇼츠</span><span class="bt"><i style="width:93.4%" title="93.4%"></i></span><b>93.4</b></div>
<div class="br"><span class="bl">인스타그램 릴스</span><span class="bt"><i style="width:30.9%" title="30.9%"></i></span><b>30.9</b></div>
<div class="br"><span class="bl">틱톡</span><span class="bt"><i style="width:21.1%" title="21.1%"></i></span><b>21.1</b></div>
<div class="br"><span class="bl">네이버 클립</span><span class="bt"><i style="width:6.7%" title="6.7%"></i></span><b>6.7</b></div>
</div>
<p class="src">자료: 문화체육관광부·한국콘텐츠진흥원, 『2025 콘텐츠 이용행태 조사』(전국 10세 이상 6,554명, 면접 조사). 복수 응답이다. 막대 길이는 100%를 끝으로 한다.[^3][^4]</p>
</figure>

다른 조사도 같은 순서를 보인다. 컨슈머인사이트가 2025년 상반기에 만 14세 이상 3,151명에게 물은 결과, 숏폼을 주로 보는 플랫폼은 유튜브 쇼츠 75%, 인스타그램 릴스 43%, 틱톡 20%, 네이버 클립 17%였다(최대 3순위 복수 응답). 숏폼을 한 번 보기 시작하면 평균 21분을 본다는 응답도 나왔다.[^21] 청소년으로 내려가면 순서가 달라진다. 한국언론진흥재단이 한국갤럽에 맡겨 2025년 6~9월 초등 4학년부터 고등 3학년까지 2,674명을 조사한 결과, 온라인 동영상 시청은 하루 200.6분이었고 가장 많이 쓰는 플랫폼으로는 인스타그램 릴스가 37.2%, 유튜브가 35.8%, 유튜브 쇼츠가 16.5%, 틱톡이 8.0%를 차지했다.[^22] 두 조사는 대상과 문항이 달라 곧바로 견줄 수 없다. 그래도 성인에게는 쇼츠가, 청소년에게는 릴스가 가장 많이 꼽히고 틱톡의 몫은 어느 연령에서도 크지 않다는 점은 읽힌다.

이용자가 숏폼을 보는 이유는 짧아서 부담이 없다는 응답이 76.0%로 가장 많았고, 재미있는 부분만 보려고(51.4%), 추천 알고리즘 때문(47.0%)이 뒤를 이었다.[^4] 응답자의 거의 절반이 알고리즘을 이유로 들었으니, 이용자들이 피드가 가져다주는 것을 보는 방식에 익숙해진 듯하다.

<figure class="chart" id="fig2">
<figcaption><b>그림 2</b> 숏폼을 보는 이유 (%)</figcaption>
<div class="bars" role="img" aria-label="짧아서 부담 없어서 76.0, 재미있는 부분만 보려고 51.4, 추천 알고리즘 때문 47.0">
<div class="br"><span class="bl">짧아서 부담 없어서</span><span class="bt"><i style="width:76%" title="76.0%"></i></span><b>76.0</b></div>
<div class="br"><span class="bl">재미있는 부분만</span><span class="bt"><i style="width:51.4%" title="51.4%"></i></span><b>51.4</b></div>
<div class="br hi"><span class="bl">추천 알고리즘 때문</span><span class="bt"><i style="width:47%" title="47.0%"></i></span><b>47.0</b></div>
</div>
<p class="src">자료: 문화체육관광부·한국콘텐츠진흥원, 『2025 콘텐츠 이용행태 조사』. 상위 세 응답만 실었다. 막대 길이는 100%를 끝으로 한다.[^4]</p>
</figure>

즐겨 보는 숏폼은 예능·오락 편집본이 62.1%로 가장 많았고, 드라마 편집본(38.1%), 생활·정보(36.9%), 뉴스·시사(31.8%), 영화 편집본(29.3%)이 뒤따랐다.[^4] 상위 두 항목과 다섯째 항목이 모두 이미 있는 방송과 영화를 잘라 다시 엮은 영상이다. 한국의 숏폼에서는 새로 찍은 영상만큼이나 원본에서 떼어 낸 장면이 밈의 재료로 돈다.

쇼핑 링크를 눌러 본 숏폼 이용자는 33.3%였고, 그중 31.4%가 실제로 샀다.[^4] 숏폼은 구매 통로로도 쓰인다. 원작 시청으로 이어지는 정도는 이보다 낮다. 콘진원이 정리한 자료에서 원작 콘텐츠 시청으로 이어진 비율은 11.3%에 그쳤다.[^3]

### 2. 해외

해외 자료도 같은 방향이다. 로이터연구소의 2025년 보고서에서 소셜 영상으로 뉴스를 보는 비율은 2020년 52%에서 2025년 65%로 올랐고, 어떤 형태든 영상으로 뉴스를 본다는 비율은 67%에서 75%로 올랐다.[^2] 2026년 보고서는 뉴스에 쓰는 플랫폼으로 페이스북 43%, 유튜브 34%, 인스타그램 26%, 틱톡 20%를 꼽았다. 틱톡의 뉴스 이용은 미국 10%, 영국 7%인 반면 태국과 케냐에서는 절반을 넘었다.[^1]

<figure class="chart" id="fig3">
<figcaption><b>그림 3</b> 영상으로 뉴스를 매주 보는 비율, 2020년과 2025년 (48개 시장 평균, %)</figcaption>
<div class="bars" role="img" aria-label="소셜 영상 2020년 52, 2025년 65. 모든 형태의 영상 2020년 67, 2025년 75">
<div class="br"><span class="bl">소셜 영상 2020</span><span class="bt"><i style="width:52%" title="52%"></i></span><b>52</b></div>
<div class="br hi"><span class="bl">소셜 영상 2025</span><span class="bt"><i style="width:65%" title="65%"></i></span><b>65</b></div>
<div class="br"><span class="bl">모든 영상 2020</span><span class="bt"><i style="width:67%" title="67%"></i></span><b>67</b></div>
<div class="br hi"><span class="bl">모든 영상 2025</span><span class="bt"><i style="width:75%" title="75%"></i></span><b>75</b></div>
</div>
<p class="src">자료: 로이터저널리즘연구소, 『디지털 뉴스 리포트 2025』. 막대 길이는 100%를 끝으로 한다.[^2]</p>
</figure>

10대의 이용은 더 잦다. 퓨리서치센터가 2025년 9월 25일부터 10월 9일까지 미국 13~17세 1,458명에게 물은 결과, 틱톡을 매일 쓴다는 응답이 61%, 인스타그램이 55%, 스냅챗이 46%였고 유튜브는 4분의 3 안팎이었다. '거의 쉬지 않고' 쓴다는 응답은 틱톡 21%, 인스타그램과 스냅챗 12%이고 유튜브는 5분의 1쯤이었다.[^23]

<figure class="chart" id="fig4">
<figcaption><b>그림 4</b> 미국 10대의 플랫폼 이용, 2025년 (%)</figcaption>
<div class="bars" role="img" aria-label="틱톡 매일 61, 거의 상시 21. 인스타그램 매일 55, 거의 상시 12. 스냅챗 매일 46, 거의 상시 12. 유튜브 매일 약 75, 거의 상시 약 20">
<div class="br"><span class="bl">유튜브 매일</span><span class="bt"><i style="width:75%" title="약 4분의 3"></i></span><b>≈75</b></div>
<div class="br hi"><span class="bl">유튜브 거의 상시</span><span class="bt"><i style="width:20%" title="약 5분의 1"></i></span><b>≈20</b></div>
<div class="br"><span class="bl">틱톡 매일</span><span class="bt"><i style="width:61%" title="61%"></i></span><b>61</b></div>
<div class="br hi"><span class="bl">틱톡 거의 상시</span><span class="bt"><i style="width:21%" title="21%"></i></span><b>21</b></div>
<div class="br"><span class="bl">인스타그램 매일</span><span class="bt"><i style="width:55%" title="55%"></i></span><b>55</b></div>
<div class="br hi"><span class="bl">인스타그램 거의 상시</span><span class="bt"><i style="width:12%" title="12%"></i></span><b>12</b></div>
<div class="br"><span class="bl">스냅챗 매일</span><span class="bt"><i style="width:46%" title="46%"></i></span><b>46</b></div>
<div class="br hi"><span class="bl">스냅챗 거의 상시</span><span class="bt"><i style="width:12%" title="12%"></i></span><b>12</b></div>
</div>
<p class="src">자료: 퓨리서치센터, 미국 13~17세 1,458명 조사(2025. 9. 25.~10. 9.). 유튜브는 원문이 '4분의 3 안팎', '5분의 1쯤'으로만 적어 근삿값(≈)으로 실었다. 막대 길이는 100%를 끝으로 한다.[^23]</p>
</figure>

유튜브는 2025년 6월 칸 라이언즈에서 쇼츠가 하루 평균 2,000억 회 넘게 재생된다고 밝혔다. 유튜브는 쇼츠 피드에 노출된 것을 모두 조회로 센다고 보도되었으므로, 이 숫자는 다른 플랫폼의 조회수와 같은 잣대가 아니다.[^24] 그래도 한 플랫폼의 한 형식이 하루에 만드는 노출의 규모는 가늠할 수 있다.

이 자료들을 이어 보면 숏폼의 유통은 두 겹으로 짜여 있다. 한 겹에서는 이용 시간이 가장 긴 소수의 플랫폼이 추천으로 영상을 나누어 준다. 다른 겹에서는 나라와 연령에 따라 쓰는 플랫폼이 갈린다. 같은 밈이 한국의 성인에게는 쇼츠로, 한국의 청소년에게는 릴스로 닿고, 미국 10대에게는 틱톡과 유튜브로 닿는다. 어느 플랫폼의 추천 방식이 바뀌느냐에 따라 영향받는 세대가 달라지는 구조다. 뒤에서 보는 규제가 플랫폼별로 갈리는 것도 이 때문이다.

## Ⅳ. 유통 구조

> [질문] 피드와 앱의 설계는 어떤 방식으로 밈을 퍼뜨리는가?

### 1. 피드는 무엇을 보고 고르는가

플랫폼이 추천 원리를 공개해도 실제 동작은 바깥에서 확인하기 어렵다. 그래서 연구자들은 가짜 계정을 여러 개 만들어 정해진 행동을 시키고 피드가 어떻게 달라지는지를 기록한다.

<aside class="term"><b>가짜 계정 감사</b> 연구자가 실제 이용자처럼 보이는 계정을 여러 개 만들어 같은 앱에서 정해진 행동을 시키고, 피드에 무엇이 뜨는지 기록해 알고리즘의 동작을 추정하는 방법. 영어로는 '삭 퍼핏(sock puppet) 감사'라 한다. 실제 이용자의 기록을 볼 수 없을 때 쓴다.</aside>

Boeker와 Urman은 2022년 감사 연구에서 접속 언어와 위치, 팔로와 좋아요 기능, 영상을 오래 보는 행동이 모두 추천 내용을 바꾼다는 것을 보였다. 그중 영향이 가장 큰 것은 팔로이고, 좋아요와 시청 비율이 그다음이었다.[^10] Vombatkere 등은 2024년 연구에서 피드 한 줄을 '이용자의 관심을 활용한 추천'과 '새 관심사를 찾아보는 추천'으로 나누어 측정하는 틀을 만들고, 시청 시간과 좋아요와 팔로가 개인화를 이끈다는 결과를 얻었다.[^11] 틱톡의 공식 설명에서 이미 밝힌 '관심 활용과 탐색의 혼합'이 바깥에서도 측정된 것이다.

Salles는 2025년 논문에서 틱톡의 성공이 예측의 정확도와 뜻밖의 발견을 함께 엮은 데 있다고 보았다.[^25] 피드가 이용자가 좋아할 것을 맞히면서 가끔 빗나가게 한다는 말이다. 필자의 해석으로는 이 빗나감이 밈의 입구가 된다. 이용자는 찾아본 적 없는 영상을 우연히 만나고, 그 영상의 형식을 따라 하는 쪽으로 넘어갈 수 있다.

정치 콘텐츠를 보면 피드가 이용자의 선택을 거의 대신한다. Ibrahim 등은 2026년 『네이처(Nature)』 논문에서 2024년 미국 대선 기간 27주 동안 틱톡에서 민주당 또는 공화당 영상을 먼저 본 가짜 계정으로 323번의 감사 실험을 하고 28만 건이 넘는 추천을 모았다. 공화당 쪽으로 시작한 계정은 같은 쪽 콘텐츠를 민주당 쪽 계정보다 약 11.5% 더 받았고, 민주당 쪽 계정은 상대 당 쪽 콘텐츠에 약 7.5% 더 노출되었다.[^12] 연구진은 '포유' 피드가 거의 전적으로 알고리즘 추천으로 채워져 이용자가 개입할 여지가 좁다는 점에서 틱톡을 실험 대상으로 골랐다. 밈 같은 정치 밖의 콘텐츠도 같은 추천 구조를 지난다.

### 2. 모방을 쉽게 만드는 설계

추천이 영상을 낯선 사람에게 데려다 놓으면, 설계가 모방의 문턱을 낮춘다. 틱톡에는 영상에 쓰인 소리를 그대로 가져와 새 영상을 찍는 '이 소리 사용(Use this sound)' 기능이 있다.[^8] Harper는 틱톡을 음악이 인터페이스의 중심에 놓인 플랫폼으로 보고, 이용자들이 모여 음악을 함께 만들고 퍼뜨리는 방식을 '바이럴 뮤지킹(viral musicking)'이라 불렀다. 이 집단 창작이 업계에 읽히고 들리게 되면서 새 중개자와 유인 구조가 음악 만들기에 끼어들었다는 것이 Harper의 논지다.[^9]

모방은 놀이로 끝나지 않고 정치와 정체성을 싣는다. Zeng과 Abidin은 틱톡이 바이럴을 추켜세우고 밈식 리믹스를 부추긴다고 보고, 립싱크나 춤 같은 형식의 밈이 '오케이 부머'라는 세대 갈등을 실어 나른 과정을 분석했다.[^26] Abidin은 앞서 2020년 틱톡 인플루언서 문화를 살피며 앱의 기능이 주의 경제와 '가시성 노동', 곧 눈에 띄기 위해 쏟는 노동을 만들어 낸다고 짚었다.[^27]

같은 세로 영상이라도 플랫폼마다 모방의 풍토는 다르다. Turvy는 2025년 논문에서 틱톡과 인스타그램의 공개 문서와 앱 기능을 견주어, 두 플랫폼이 진정성, 창의성, 공동체, 발견이라는 네 주제를 서로 다르게 풀어내고 그 차이가 서로 다른 창작 문화를 만든다고 분석했다.[^28] 한 밈이 플랫폼을 옮기면 형식이 달라지는 일이 흔한 것도 이런 차이와 이어서 읽을 수 있다.

알고리즘 의식은 말도 바꾼다. Klug 등은 2023년 연구에서 틱톡 창작자들이 삭제나 노출 제한을 피하려고 단어를 바꿔 쓰는 '알고스피크(algospeak)'를 쓴다고 보고했다. 이 방편은 부당한 제재를 피하게 해 주지만 질 좋은 콘텐츠를 만드는 데는 걸림돌이 되는 일이 많다고 한다.[^29] 밈에서 흔히 보이는 철자 비틀기와 은어의 일부는 이렇게 알고리즘의 조정을 피하려다 생겼을 것이다.

<p class="tcap" id="tab1"><b>표 1</b> 숏폼 한 편이 밈이 되는 경로</p>

| 단계 | 일어나는 일 | 연구 근거 |
|---|---|---|
| 1 노출 | 추천 피드가 관심 활용과 탐색을 섞어 낯선 영상을 보여 준다. | 틱톡 공개 설명, Vombatkere 등 |
| 2 반응 | 끝까지 보기, 팔로, 좋아요 같은 강한 신호가 다음 노출을 늘린다. | Boeker·Urman, Klug 등 |
| 3 모방 | 같은 소리와 동작, 자막 틀로 다시 찍는다. | Zulli·Zulli, 조세진·한혜원 |
| 4 변주 | 새 소리와 새 맥락을 얹어 의미가 바뀐다. | Zeng·Abidin |
| 5 재가공 | 방송·영화 장면을 잘라 붙이거나 편집본으로 되묶는다. | 콘진원 조사, Lee·Kim |
| 6 전이 | 곡이나 상품, 원작으로 일부가 옮겨 간다. | Harper, Winkler 등 |

<p class="src">자료: 본문에서 다룬 선행 연구를 단계로 묶은 도식이다. 단계의 순서는 연구들이 설명하는 흐름을 이은 것이고, 모든 밈이 여섯 단계를 거치는 것은 아니다.</p>

### 3. 이용자가 알고리즘을 읽는 방식

이용자들은 알고리즘이 어떻게 움직이는지 나름대로 짐작하며 영상을 만든다. Klug 등은 2021년 연구에서 틱톡 이용자 28명과 인터뷰해, 이용자들이 영상 반응과 올리는 시간, 해시태그를 쌓는 방법이 노출을 좌우한다고 믿는다는 것을 확인했다. 이어 인기 영상 목록에서 모은 영상 30만 617건을 분석했더니 댓글·좋아요·공유 같은 반응이 많을수록, 또 특정 시간대에 올릴수록 인기 영상에 오를 가능성이 높았다. 인기 해시태그를 쌓는 방법은 효과가 확인되지 않았다.[^30]

알고리즘은 이용자에게 낯설기만 한 대상도 아니다. Taylor와 Chen은 사전 등록한 두 연구, 곧 설문과 2주간의 일기 조사에서 포유 피드가 자신의 정체성과 닿는 긍정적 콘텐츠를 자주 보여 준다고 느낄수록 알고리즘이 자기 반응에 응답한다는 인식이 높고, 그 인식이 높을수록 사회적 연결감도 높다는 결과를 얻었다.[^31] 알고리즘이 사회적 연결을 해친다는 통념과 다른 결과다. Kang과 Lou의 인터뷰 연구에서도 이용자들은 개인화를 받아들이면서 알고리즘이 자기 취향에 맞도록 의도적으로 영향을 주고 있었다.[^32]

### 4. 재가공이 만드는 두 번째 유통

한국의 숏폼에서는 이미 있는 방송과 영화를 잘라 다시 엮은 영상이 많다. 앞서 본 대로 예능·오락 편집본이 62.1%, 드라마 편집본이 38.1%였다.[^4] 이런 재가공 영상이 원본과 어떤 관계인지를 다룬 연구가 두 편 있다.

Lee와 Kim은 2025년 논문에서 원본과 재가공 영상을 모두 본 경험이 있는 이용자를 조사했다. 재가공 영상이 원본을 대체하거나 보완한다는 인식, 비용 면의 이점, 주변 사람들의 규범이 원본을 거부하려는 의도에 유의하게 영향을 주었고, 설명력이 가장 큰 변수는 집단 규범이었다.[^33] Baek과 Kim은 2026년 연구에서 재가공형 숏폼 드라마에 만족할수록 본편을 보려는 의향이 달라진다고 보고하며 두 콘텐츠를 서로 보완해 쓸 가능성을 짚었다.[^34] 두 연구는 대상과 문항이 달라 결과를 곧바로 견줄 수 없다. 두 연구를 함께 보면 재가공은 원본을 밀어낼 수도, 본편으로 끌어올 수도 있다.

## Ⅴ. 밈의 수명

> [질문] 퍼진 밈은 얼마나 오래 살아남는가?

### 1. 한정된 주의와 짧아지는 수명

밈이 얼마나 오래 사는지를 직접 잰 연구는 틱톡 밖에 더 많다. 그 구조를 먼저 읽어 두면 숏폼에서 일어나는 일을 해석하기 쉽다.

Weng 등은 2012년 『사이언티픽 리포트(Scientific Reports)』 논문에서, 사람들이 받는 정보 중 일부에만 주의를 줄 수 있는 세계를 모형으로 만들었다. 이 모형에서는 몇 개의 밈만 크게 퍼지고 대부분은 퍼지지 않으며, 밈마다 인기와 지속 기간이 크게 다르다. 이 차이는 밈의 내용이 가진 가치를 가정하지 않고도 주의의 경쟁과 네트워크 구조만으로 설명되었고, 결과는 트위터 자료와 일치했다.[^13] 다시 말해 어떤 밈의 성공에는 내용의 재미 말고도 같은 시간에 다른 콘텐츠와 벌이는 주의 경쟁이 크게 작용할 수 있다.

Lorenz-Spreen 등은 2019년 『네이처 커뮤니케이션즈』 논문에서 여러 영역의 수십 년치 자료를 모아, 문화 항목이 집단의 주의를 받는 곡선이 가팔라지고 기간은 짧아졌다는 것을 보였다. 모형은 콘텐츠의 생산과 소비가 늘어 주의가 더 빨리 소진되기 때문이라고 설명했다.[^14] Ford 등은 2023년 레딧의 밈을 생태계에 견주어 분석했다. 밈의 개체 수는 10년 동안 전체 콘텐츠 생산량과 거의 같은 비율로 늘었고, 밈의 다양성은 공동체 수준에서 조금 줄었으며, 밈의 평균 수명은 크게 짧아졌다. 연구진은 이를 한정된 주의를 두고 벌어지는 경쟁이 심해진 증거로 읽었다.[^15] Coscia는 이보다 앞서 2013년 밈 사이트 퀵밈(Quickmeme)의 수백 개 밈과 수천 개 구현 자료로 밈이 성공하는 데 영향을 주는 특성을 통계로 서술했다.[^35]

앞의 두 연구를 이으면, 콘텐츠가 늘수록 주의가 빨리 소진되어 밈이 난립하다 일찍 사라진다. 숏폼은 올리는 문턱이 낮고 피드가 끊임없이 새것을 내보내므로, 이 압력이 가장 세게 걸리는 곳이라고 짐작할 수 있다. 다만 이 연구들은 틱톡의 소리 한 건이나 챌린지 하나의 수명을 직접 재지 않았다. 숏폼에서 밈의 수명이 얼마나 줄었는지는 같은 방법을 틱톡 자료에 적용한 연구가 나와야 숫자로 말할 수 있다.

숏폼 피드의 구조는 이 가정과 닮았다. 화면에는 한 번에 영상 한 편이 뜨고, 넘기면 다음 영상이 오며, 이용자가 하루에 쓸 수 있는 시간은 정해져 있다. 새로 올라온 영상은 그 시간을 두고 앞서 퍼진 영상과 다툰다. 이 조건에서는 밈이 하나 터질 때마다 다른 밈이 밀려난다.

### 2. 2024~2026년의 밈과 사건

최근 두 해의 밈과 사건을 연표로 놓는다.

<p class="tcap" id="tab2"><b>표 2</b> 숏폼·밈과 관련한 주요 사건, 2024년 12월~2026년 12월</p>

| 시점 | 사건 | 성격 |
|---|---|---|
| 2024. 12. 2. | 옥스퍼드, 올해의 단어로 '브레인 롯' 선정(사용 빈도 230% 증가)[^5] | 어휘 |
| 2025. 3. 25. 무렵 | 챗GPT 이미지 생성기로 사진을 지브리풍으로 바꾸는 유행, 곧이어 OpenAI가 생존 작가 화풍 요청을 거절하도록 했다고 보도[^36] | 밈, 정책 |
| 2025. 6. | 유튜브 쇼츠 하루 평균 2,000억 회 재생[^24] | 규모 |
| 2025. 9. 말 | AI 영상 앱 소라 출시, 닷새 안에 100만 내려받기[^37] | 서비스 |
| 2025. 10. 28. | Dictionary.com, 올해의 단어로 '67' 선정[^38] | 밈, 어휘 |
| 2025. 11. 19. | 틱톡, AI 생성 콘텐츠 노출 조절 기능 예고와 보이지 않는 워터마크 시험 발표[^39] | 정책 |
| 2025. 12. 10. | 호주, 16세 미만 소셜미디어 계정 보유 금지 시행[^40] | 규제 |
| 2025. 12. 중순 | 메리엄웹스터, 올해의 단어로 '슬롭' 선정[^6] | 어휘 |
| 2026. 1. 23. | 틱톡 미국 합작법인 출범 발표, 추천 알고리즘을 미국 자료로 재학습[^41] | 소유 |
| 2026. 2. 6. | 집행위, 틱톡의 중독 설계가 디지털서비스법 위반이라는 예비 판단[^42] | 규제 |
| 2026. 3. 24. | OpenAI, 소라 종료 발표[^37] | 서비스 |
| 2026. 7~12. | 한국, 청소년 소셜미디어 규제 논의(표 3 참조) | 규제 |

<p class="src">자료: 각 행 끝 각주의 공식 문서와 보도.</p>

지브리풍 사진은 2025년 3월 25일 무렵 챗GPT에 이미지 생성기가 들어가면서 순식간에 피드를 채웠고, OpenAI가 곧 생존 작가의 화풍을 요청하면 거절하도록 시스템 설명서에 적었다고 보도되었다.[^36] '67'은 스크릴라(Skrilla)의 노래 「Doot Doot (6 7)」에서 나왔다고 알려졌고, 농구 선수와 '67 키드' 영상이 퍼뜨렸으며, 사전 사이트는 이 말의 검색이 6월 이후 여섯 배 넘게 늘었다고 밝혔다.[^38] 이 말은 뜻이 분명하지 않고, 아무 질문에나 답으로 쓰이기도 한다.

### 3. 수명을 읽는 법

두 사례에는 공통점이 하나 있다. 만들기 쉽고 따라 하기 쉬운 형식이라는 점이다. 지브리풍 변환은 사진 한 장과 한 줄 요청이면 끝났고, '67'은 손동작 하나로 따라 할 수 있었다. 이용자가 힘들이지 않고 낼 수 있는 변주가 많을수록 밈은 빨리 번지고, 그만큼 피드에서 빨리 같아 보인다. Weng의 모형과 Ford의 결과에 비추면 쉽게 퍼지는 만큼 쉽게 포화된다는 것이 필자의 해석이다. 개별 밈의 수명을 쟀다는 뜻이 아니고, 공개된 자료에서 사례들이 같은 쪽을 가리킨다는 정도의 읽기다.

변주가 이어지면 수명은 다르게 흐른다. 사전 사이트는 '67'에서 갈라져 나온 말로 '식스센디(six-sendy)'와 '41'을 들었다.[^38] 같은 틀을 이용자가 계속 바꿔 쓰면 한 번의 큰 유행이 여러 번의 작은 유행으로 쪼개져 이어진다. Shifman의 틀로 보면 내용과 형식은 두고 태도만 바꾸는 변주가 그 역할을 한다. 이 역시 필자의 해석이며, 이 쪼개짐이 수명을 실제로 늘리는지는 시계열 자료가 있어야 확인된다.

## Ⅵ. 음원으로 번지는 경로

> [질문] 숏폼에서 얻은 인기는 음원과 상품으로 얼마나 옮겨 가는가?

### 1. 상위 10% 곡이 틱톡 영상 제작의 96%를 차지한다

숏폼의 인기가 가장 분명하게 다른 시장으로 옮겨 가는 곳은 음악이다. Harper가 짚은 대로 틱톡은 음악이 기업의 홍보 언어와 앱 화면의 중심에 놓인 플랫폼이다. 같은 소리를 쓰는 영상이 한꺼번에 쌓이면서 이름 없는 이용자들의 놀이가 곡의 인지도를 끌어올린다. Harper는 이런 집단 창작 가운데 우스꽝스러운 신기한 작품이 큰 정서적 울림을 얻는 경우가 많다고 보았다.[^9]

Ta 등은 틱톡과 스포티파이의 일간 인기곡 차트 2년치를 모아 두 플랫폼의 인기곡이 어떻게 다른지, 서로에게 어떤 영향을 주는지 분석했다. 메이저 음반사의 비중과 장르, 콘텐츠 특성이 두 플랫폼의 인기곡에서 뚜렷이 달랐고, 스포티파이의 인기가 틱톡보다 앞설 수 있다는 증거도 일부 있었다.[^43] 틱톡에서 뜬 곡이 스포티파이로 간다는 통념과 순서가 거꾸로인 경우가 있다는 뜻이다.

가장 강한 증거는 계약 분쟁에서 나왔다. 유니버설뮤직그룹(이하 UMG)이 틱톡에서 자사 음원을 모두 뺐던 일을 자연 실험으로 삼은 연구들이 틱톡이 스트리밍 수요를 늘리는지 잠식하는지를 두고 엇갈린 결론을 냈다. Winkler 등은 2026년 논문에서 그 차이가 분석 방식에서 나온다는 것을 보이고, 틱톡 접근을 막으면 스포티파이에서 UMG 곡의 수요가 전체적으로 줄고 그 손실이 바이럴 곡에 몰리며 긴 꼬리의 곡에서는 의미 있는 변화가 없다고 보았다. 2025년 미국의 틱톡 접속 장애에서도 같은 방향의 결과가 나왔고, 틱톡 노출을 잃으면 플레이리스트 편입이 줄어 수요 감소가 길어졌다. 연구진의 자료에서 상위 10% 곡이 틱톡 영상 제작의 96%와 스포티파이 재생의 76%를 차지했다.[^44]

<figure class="chart" id="fig5">
<figcaption><b>그림 5</b> 틱톡 영상 제작과 스포티파이 재생에서 상위 10% 곡이 차지하는 몫 (%)</figcaption>
<div class="bars" role="img" aria-label="틱톡 영상 제작 건수 96, 스포티파이 재생 76">
<div class="br hi"><span class="bl">틱톡 영상 제작</span><span class="bt"><i style="width:96%" title="96%"></i></span><b>96</b></div>
<div class="br"><span class="bl">스포티파이 재생</span><span class="bt"><i style="width:76%" title="76%"></i></span><b>76</b></div>
</div>
<p class="src">자료: Winkler 등의 분석 자료(UMG 음원 철수 연구). 막대 길이는 100%를 끝으로 한다.[^44]</p>
</figure>

Winkler 등의 자료에서 상위 10%가 영상 제작의 96%를 차지했으므로, 숏폼이 음원 시장에 주는 힘은 소수의 곡에 쏠려 있고 틱톡에서 영상이 만들어지는 곡은 극소수다.

### 2. 한국의 경우

한국에서는 틱톡과 음악 앱을 직접 잇는 장치가 있다. 2024년 11월 보도에 따르면 틱톡은 매주 인기 음원 30곡을 멜론DJ 서비스의 틱톡 계정으로 '틱톡 주간차트' 플레이리스트에 올리고, 멜론과 제휴해 틱톡에서 찾은 노래를 멜론 앱에 저장하는 기능을 도입했다. 그해 10월 넷째 주 주간차트 1위는 블랙핑크 로제의 「APT.」였고, 마리탱의 「가장 예쁜 별을 너에게」는 숏폼 200만 개 이상에, 오데타리(Odetari)의 「KEEP UP」은 140만 개 이상에 쓰였다.[^45] 「APT.」는 틱톡의 '2025 올해의 음악'에서 국내 1위, 글로벌 6위에 올랐다고 소속사가 밝혔다.[^46]

이런 사례로 보면 한국에서는 숏폼의 유행과 음원 소비가 닿는 경로가 제도처럼 갖춰져 있다. 콘진원의 11.3%는 영상 콘텐츠의 원작 시청에 대한 값이어서 음원에 그대로 대입할 수 없다. 음원에서는 Winkler 등의 결과처럼 틱톡 노출이 스트리밍 수요를 지탱한다는 증거가 있고, 그 효과는 바이럴 곡에 몰려 있다.

### 3. 상품으로의 전이

숏폼에서 옮겨 가는 것은 곡만이 아니다. 앞서 본 콘진원 조사에서 숏폼 이용자의 33.3%가 영상 속 쇼핑 링크에 들어갔고, 그중 31.4%가 샀다.[^4] 두 비율을 이어 계산하면 숏폼 이용자 열 명 가운데 한 명꼴(약 10.5%)이 링크로 구매한 경험이 있다. 원작 시청으로 이어진 비율 11.3%와 비슷한 크기다. 두 비율은 분모가 달라 크기를 가늠하는 데만 쓴다.

## Ⅶ. AI가 만든 밈

> [질문] AI가 밈을 만드는 비용을 낮추면 앞의 구조는 어떻게 달라지는가?

### 1. 올해의 단어가 브레인 롯에서 슬롭으로 옮겨 갔다

옥스퍼드가 2024년 '브레인 롯'을 고르고 이듬해 메리엄웹스터가 '슬롭'을 골랐다는 사실은 위에서 보았다. 메리엄웹스터는 슬롭을 AI로 대량 생산하는 저품질 디지털 콘텐츠로 정의하고, 한 해 동안 쏟아진 터무니없는 영상과 쓸모없는 AI 글을 이유로 들었다. 두려움보다 조롱의 어조로 AI를 대하는 말이라고도 설명했다.[^6]

### 2. AI 슬롭의 규모

영상 편집 서비스 업체 카피잉(Kapwing)은 2025년 10월 자료로 유튜브 쇼츠를 조사했다. 새 계정을 만들어 맨 처음 받은 쇼츠 500개를 살폈더니 104개, 약 21%가 AI가 만든 영상이었고 33%는 뜻 없이 반복해 보게 만드는 '브레인 롯'으로 분류되었다. 나라별 인기 채널 상위 100개씩 약 1만 5,000개를 훑은 결과 278개가 AI 슬롭 채널이었고, 이들의 조회수는 합쳐 630억 회, 구독자는 2억 2,100만 명, 연 추정 수익은 약 1억 1,700만 달러였다. 나라별로는 스페인이 구독자 수에서, 한국이 조회수(84억 5,000만 회)에서 앞선 국가에 들었다.[^47]

<figure class="chart" id="fig6">
<figcaption><b>그림 6</b> 새 계정이 처음 받은 쇼츠 500개의 구성 (%)</figcaption>
<div class="bars" role="img" aria-label="AI 생성 영상 약 21, 브레인 롯 33">
<div class="br hi"><span class="bl">AI 생성 영상</span><span class="bt"><i style="width:20.8%" title="104개, 약 21%"></i></span><b>≈21</b></div>
<div class="br"><span class="bl">브레인 롯</span><span class="bt"><i style="width:33%" title="33%"></i></span><b>33</b></div>
</div>
<p class="src">자료: 카피잉 분석(2025. 10. 자료), 데일리 닷 보도. 두 범주가 겹치는지는 보도에 나와 있지 않다. 막대 길이는 100%를 끝으로 한다.[^47]</p>
</figure>

500개 표본은 새 계정 하나가 받은 추천이어서 이용자 전체의 노출 비율로 읽을 수 없다. 채널 조사로는 인기 채널 목록 안에서 AI 슬롭으로 분류된 채널의 규모를 알 수 있다. 한국 채널의 조회수가 큰 나라로 꼽혔다는 점은 한국 이용자에게 같은 채널이 얼마나 노출되는지 따로 살펴야 할 이유가 된다.

### 3. 정치와 밈

AI 밈은 웃음에만 쓰이지 않는다. Gross와 Colson은 2025년 논문에서 2024~2025년 루마니아 선거를 사례로, 후보들이 AI가 만든 밈과 조잡한 이미지를 일부러 써서 진정성을 연출하고 민족주의 서사를 퍼뜨리며 전통 매체의 검증을 피했다고 분석했다. 연구진은 AI 슬롭이 지식의 기반을 흔들고 정치 소통을 바꾸며 오락과 허위 정보와 선전의 경계를 흐린다고 주장했다.[^48] 밈은 값싸고 빨리 퍼지는 전달 수단이며, 이 수단을 선거 소통에 쓴 사례를 연구자들이 보고하기 시작했다.

### 4. 소라 앱의 반년

AI가 만든 영상만으로 채운 피드를 목표로 한 시도가 소라였다. OpenAI는 2025년 9월 말 소라 앱을 내놓았고, 앱은 닷새가 안 되어 내려받기 100만 건을 넘겼다. 2026년 3월 24일 OpenAI는 X에 "소라와 작별한다"는 글을 올렸다. 글에는 이유가 적혀 있지 않았고, CNBC는 상장 가능성을 앞두고 비용을 줄이려는 결정으로 풀이했다. 디즈니가 앞서 발표했던 10억 달러 투자는 성사되지 않았다.[^37] 이용 열기가 가라앉았다고 보도되었을 뿐 이용자 수 변화를 담은 공식 자료는 없다.

소라는 AI 영상만으로 새 피드를 세우려 했고 반 년 만에 접혔다. 같은 시기 틱톡과 쇼츠에서는 AI 영상이 기존 피드의 한 갈래로 퍼지고 있었다. 필자는 이를 밈의 유통에서 영상을 만드는 도구보다 이미 사람이 모여 있는 피드가 더 큰 힘을 가진다는 신호로 읽는다. 사례 하나에 기댄 해석이다.

### 5. 플랫폼의 대응

틱톡은 2025년 11월 19일 '토픽 관리' 안에 AI 생성 콘텐츠를 늘리거나 줄이는 조절 기능을 넣겠다고 발표했다. 끌 수는 없고 줄이거나 늘릴 수만 있다. 함께 보이지 않는 워터마크를 시험한다고 했는데, 틱톡의 AI 제작 도구로 만든 영상과 콘텐츠 자격 증명을 붙여 올린 영상에 적용되며 다른 곳에 다시 올려도 AI 표시가 지워지지 않게 하려는 장치다.[^39] 틱톡이 고른 방식은 AI 생성물을 줄이는 선택지를 이용자에게 쥐여 주는 것이다.

OpenAI가 지브리풍 유행 직후 생존 작가의 화풍을 요청하면 거절하도록 정한 것도 대응이다.[^36] 밈의 재료가 되는 화풍을 누가 쓸 수 있는지가 쟁점으로 떠올랐다.

### 6. 챗봇으로 뉴스를 보는 사람이 10%, 한국은 14%가 되었다

AI는 밈을 만드는 비용만 바꾸지 않는다. Kang과 Lou는 2022년 틱톡 이용자 인터뷰에서 AI가 콘텐츠 제작과 네트워킹을 돕는다고 보았다.[^32] AI가 영상을 직접 만들면 모방의 대상은 사람의 몸짓에서 모델이 내놓는 장면으로 옮겨 간다. 같은 틀을 따라 찍는 일이 같은 요청문을 따라 입력하는 일로 바뀌는 것이다. 지브리풍 변환이 그랬다.

찾는 쪽에서도 변화가 시작되었다. 로이터연구소의 2026년 보고서에서 AI 챗봇으로 뉴스를 매주 본다는 사람은 10%로 전해의 7%에서 늘었고, 35세 미만에서는 16%였다. 한국은 14%로 1년 사이 두 배가 된 시장으로 꼽혔다. 챗봇 답변을 믿는다는 사람은 20%에 그쳤으며, 온라인에서 무엇이 진짜이고 가짜인지 걱정한다는 응답은 62%로 4%포인트 늘었다.[^1]

## Ⅷ. 최근 쟁점

> [질문] AI 생성물의 확산과 청소년 보호 논의는 규제를 어디로 이끄는가?

### 1. 중독 설계를 겨냥한 규제

규제가 손대는 곳은 영상이 나오는 방식이다.

<p class="tcap" id="tab3"><b>표 3</b> 숏폼 유통 설계를 겨냥한 규제와 소유 구조 변화, 2025~2026년</p>

| 지역 | 시점 | 내용 | 상태 |
|---|---|---|---|
| 호주 | 2025. 12. 10. 시행 | 16세 미만 소셜미디어 계정 보유 금지, 유튜브, 틱톡, 스냅챗, X 등 적용 | 시행 한 달 만에 약 470만 계정 제거 보고[^40] |
| 유럽연합 | 2026. 2. 6. | 틱톡의 무한 스크롤·자동 재생·알림·추천 시스템이 디지털서비스법 위반이라는 예비 판단 | 예비 판단, 조사 계속[^42] |
| 미국 | 2026. 1. 23. | 틱톡 미국 합작법인 출범, 바이트댄스 지분 19.9%, 추천 알고리즘 미국 자료로 재학습 | 출범[^41] |
| 한국 | 2026. 7~12. | 가입 연령 제한, 연령 확인, 추천 알고리즘·무한 스크롤 제한 검토 | 국회에 법안 9건 계류, 처리된 것 없음[^49][^50] |

<p class="src">자료: 각 칸의 각주.</p>

집행위는 2026년 2월 6일 틱톡의 무한 스크롤과 자동 재생, 푸시 알림과 개인화 추천 시스템이 이용자의 건강, 특히 미성년자와 취약한 성인의 건강에 미치는 영향을 충분히 평가하지 않았다고 예비 판단했다. 야간 이용과 앱을 여는 횟수 같은 강박적 사용의 징후도 무시했고, 화면 시간 관리와 부모 통제 도구는 쉽게 끌 수 있어 효과가 제한적이라고 보았다. 집행위는 "틱톡은 서비스의 기본 설계를 바꿔야 한다"고 밝혔다. 이는 디지털서비스법(Digital Services Act)에 따른 예비 판단이며 최종 결정은 아니다.[^42] 쟁점이 된 기능 목록에 개인화 추천 시스템이 들어 있다.

호주는 2025년 12월 10일부터 16세 미만의 소셜미디어 계정 보유를 금지했다. 호주 인터넷 규제기관 이세이프티(eSafety)는 시행 약 한 달 뒤 플랫폼들이 16세 미만 계정 약 470만 개를 없앴다고 밝혔고, 완전한 준수를 선언하기에는 이르다고 했다.[^40]

### 2. 알고리즘을 누가 쥐는가

2026년 1월 23일 틱톡이 발표한 미국 합작법인은 미국과 해외 투자자들이 지분 80.1%를, 바이트댄스가 19.9%를 갖는다. 추천 알고리즘은 미국 이용자 자료로만 다시 학습시키고 오라클의 클라우드 안에서 운영한다.[^41] 재학습 이후 미국 앱의 추천은 다른 자료에 기대게 된다. 이 변화가 밈이 퍼지는 모양에 미칠 영향은 아직 측정되지 않았다. 추천의 입력이 노출의 차이로 이어진다는 감사 연구의 결과를 감안하면, 지켜볼 일은 재학습 이후의 추천을 같은 방법으로 감사하는 것이다.

### 3. 한국의 청소년 소셜미디어 규제 논의

한국의 논의는 2026년 7월에 본격화했다. 방송미디어통신위원회(이하 방미통위)는 7월 15일 대통령 업무보고 사전 브리핑에서 사업자의 본인·연령 인증 의무 강화, 부모 통제 기능 의무 탑재, 무한 스크롤과 자동 재생을 보호자 동의 없이는 작동하지 않게 하는 방안을 검토 중이라고 밝혔다.[^51] 8월 3일 보도에서는 만 14세 미만 가입 제한과 만 19세 미만에게 무한 스크롤과 추천 알고리즘 같은 중독 유발 기능을 제한하는 안이 거론되었고, 정부는 연말까지 최종 개정안을 마련할 계획이라고 했다.[^52]

11월 8일 방미통위는 만 14세 미만 가입 제한과 연령 확인 의무화를 검토하며 부모 동의가 있으면 예외로 두는 방식을 생각하고 있다고 밝혔다. 맞춤형 추천과 무한 스크롤을 청소년 계정에 기본으로 제공하지 않는 방안도 포함되었으나 어떤 기능을 어디까지 제한할지는 정해지지 않았고, 대응 방안은 내년 상반기까지 마련한다고 했다. 8월에 '연내'라 했던 일정이 11월에는 '내년 상반기'가 되었다. 이때 국회에는 청소년 소셜미디어 이용 제한과 관련한 정보통신망법 개정안 9건이 계류 중이었다.[^49]

12월 2일에는 더불어민주당 김남국, 김태선, 백승아, 윤건영, 이연희 의원이 국회 소통관에서 기자회견을 열고 연령 확인 의무화, 맞춤형 추천 알고리즘과 심야 알림 제한, 국내외 대형 소셜미디어 기업에 보호 의무를 지우고 제재하는 내용을 담은 입법을 촉구했다. 기사는 쇼츠를 보는 아이들의 절반 이상이 유해 콘텐츠를 접했고 그 경로의 80%가 추천 알고리즘이라는 수치와, 전국지표조사(NBS)에서 만 14세 미만 가입 제한에 찬성한다는 응답이 57%, 반대가 35%였다는 수치를 소개했다. 한국에서는 2024년 7월 첫 법안이 발의된 뒤 약 9건이 제출됐으나 처리된 법안은 없다고 전했다.[^50] 이 수치들은 기사가 옮긴 것이다. 같은 기사는 호주가 지난해 12월 16세 미만의 계정 보유를 금지했고 영국이 내년 시행을 앞두고 있으며 프랑스는 위헌 결정 뒤 새 법안을 준비하고 있다고 전하면서, 청소년 소셜미디어 규제법을 처리한 나라가 20개를 넘는다고 소개했다.[^50]

논점은 두 가지로 모인다. 첫째, 적용 대상의 범위다. 8월 보도에서 방미통위 관계자는 유튜브, 인스타그램, 틱톡, 스레드, 페이스북처럼 계정이나 채널로 불특정 다수와 상호작용하는 서비스를 기준으로 삼겠다고 했다. 반면 국회에 발의된 법안 가운데에는 소셜미디어 정의가 넓어 이메일과 메신저까지 포함될 수 있는 것이 있고, 정의를 좁히면 유튜브 쇼츠가 빠질 수 있다는 지적도 있다.[^52] 한국 숏폼의 중심이 쇼츠인 만큼 정의가 어디에 선을 긋느냐가 규제의 범위를 좌우한다. 둘째, 사업자의 반발과 통상 문제다. 무한 스크롤과 자동 재생, 맞춤 추천은 체류 시간과 광고 수익에 직결되어 반발이 예상되고, 해외 사업자가 대부분이라 통상 갈등 가능성도 제기되었다. 방미통위는 국내외 사업자에게 똑같이 적용되고 미국과 유럽도 비슷한 입법을 하고 있다고 설명했다.[^52]

### 4. 감사 연구가 규제의 근거가 되는 과정

규제는 알고리즘의 동작을 확인할 수단을 요구한다. Solarova 등은 2026년 논문에서 미성년자와 성인으로 꾸민 가짜 계정을 틱톡에 풀어 광고와 추천을 비교했다. 디지털서비스법은 미성년자에게 이용자 정보를 바탕으로 한 맞춤 광고를 금지하지만, 광고의 정의가 좁아 인플루언서 협찬이나 브랜드 홍보 콘텐츠는 빠진다는 점을 실증 자료로 처음 보인 연구다.[^53] Bekavac 등은 같은 해 논문에서 초대형 온라인 플랫폼이 제공하는 자료가 특정 이용자층이나 집계 통계, 선별된 자료로 제한되어 있어 이용자 수준의 감사 방법이 새로 필요하다고 짚었다.[^54] 감사 연구가 늘면 규제는 구체적인 기능을 겨냥하게 되고, 플랫폼은 자료를 열라는 압력을 받는다.

### 5. 저작권과 재가공

재가공 숏폼은 원본의 권리자와 부딪친다. Lee와 Kim의 연구는 재가공 영상이 원본을 무단으로 쓰면서 저작권 침해 같은 법적 문제를 낳기도 한다는 점을 출발점으로 삼았다.[^33] 한국에서 예능·오락 편집본이 숏폼 종류 가운데 가장 많이 시청된다는 점은 앞서 보았다. 챌린지의 소리와 편집본의 장면은 대개 누군가의 저작물이다. UMG가 틱톡에서 음원을 뺀 일은 밈의 재료가 되는 소리와 장면의 권리를 둘러싼 협상이 계속된다는 사례다.[^44] Chung은 한국 숏폼 산업의 지속 가능성을 가로막는 문제로 수익의 불안정, 콘텐츠 품질 관리, 저작권과 윤리의 위험을 들고, 이를 풀 길로 여러 이해관계자가 함께하는 거버넌스와 투명한 알고리즘, 공정한 수익 배분 틀, 규제의 틀을 제시했다.[^17]

## Ⅸ. 전망

> [질문] 앞의 근거로 볼 때 무엇이 달라지고 무엇을 지켜봐야 하는가?

쟁점은 아직 결론이 나지 않았으므로 이 장에서는 앞의 근거가 가리키는 방향만 짚는다. 이 장은 앞의 근거에서 끌어낸 해석이며 예측이 아니다. 각 항목 끝에는 이후 지켜볼 지표를 붙였다.

첫째, 밈의 수명은 짧아지는 쪽으로 계속 움직일 가능성이 크다. 콘텐츠가 늘수록 주의가 더 빨리 소진된다는 연구 결과가 있고,[^14][^15] AI가 제작 비용을 크게 낮추었기 때문이다. 이 추세를 막는 요인은 아직 보이지 않는다. 다만 소라처럼 이용자가 AI 영상만의 피드에 머물지 않은 사례도 있다. 확인할 일은 한국 이용자를 대상으로 챌린지와 소리의 수명을 직접 재는 것이다.

둘째, 한국의 추천 기본값이 바뀔 수 있다. 청소년 계정에 맞춤형 추천과 무한 스크롤을 기본으로 제공하지 않는 안이 입법되면, 이 연령대에서 밈이 퍼지는 길이 추천에서 검색과 지인 공유로 옮겨 갈 수 있다. 밈은 같은 형식을 많은 사람이 동시에 보아야 크게 퍼지는데, 개인화가 줄면 같은 영상을 한꺼번에 보는 일이 늘 수도 줄 수도 있다. 이 방향은 정해진 것이 없고, 입법 결과가 나와야 판단할 수 있다. 국회가 계류 중인 9건을 병합 심사한 결과와 방미통위가 내년 상반기까지 내놓을 대응 방안이 첫 확인 지점이다.

셋째, 음원으로의 전이는 소수의 곡에 계속 몰릴 가능성이 크다. 상위 10% 곡이 영상 제작의 96%를 차지하는 쏠림이 있고,[^44] 이 쏠림이 플랫폼 설계에서 나온 것이라면 설계가 바뀌지 않는 한 유지된다. 지켜볼 지표는 한국 곡을 대상으로 한 같은 분석이다.

넷째, 표시와 선택권이 쟁점이 된다. 틱톡이 AI 노출을 줄이는 조절 기능을 넣고 유럽 규제기관이 설계를 겨냥하는 흐름은 이용자에게 무엇이 어떤 이유로 보이는지를 알려 주는 쪽으로 이어진다. 이용자가 자기 피드를 조정할 수 있게 되면 밈의 확산 모양도 이용자 설정에 따라 갈라질 것이다. 집행위의 최종 결정과 틱톡 미국 합작법인의 재학습 이후 추천을 따로 살피는 감사가 이 방향을 확인할 자료가 된다.

## Ⅹ. 결론

> [질문] 서론에서 던진 질문에 이 연구는 어떻게 답하는가?

이 연구는 숏폼 피드에서 밈이 퍼지고 사라지는 구조를 여섯 대목으로 나누어 읽었다. 추천은 이용자의 행동에 반응하면서도 낯선 영상을 일부러 섞는다. 설계는 같은 소리와 형식으로 따라 하기 쉽게 만들고, 따라 한 영상들이 모여 밈이 된다. 한국에서는 방송과 영화의 편집본이 큰 몫을 차지하며, 그 시청이 원작으로 이어지는 비율은 11.3%다. 연구들은 밈의 수명이 한정된 주의를 두고 벌이는 경쟁 때문에 짧아진다고 보고, 숏폼에서 곡으로 옮겨 가는 효과는 소수의 곡에 쏠려 있다.

2025~2026년에는 두 가지가 겹쳤다. AI가 밈의 생산 비용을 없애면서 슬롭이라는 말이 올해의 단어가 되었고, 각국이 추천 시스템과 무한 스크롤을 규제 대상으로 올려놓았다. 한국의 입법 논의는 2026년 12월 현재 국회에 9건이 계류한 단계다. 이 글의 한계는 틱톡 안에서 밈의 수명을 직접 잰 연구가 아직 드물다는 점이다.

## 참고문헌

1. 로이터저널리즘연구소. 『Digital News Report 2026』 요약(Executive summary). 2026. 6. 16. reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary
2. 로이터저널리즘연구소. 『Digital News Report 2025』 요약(Executive summary). 2025. reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/dnr-executive-summary
3. 한국콘텐츠진흥원. 『콘텐츠산업 동향』 웹진 39호, 『2025 콘텐츠 이용행태 조사』 인용 꼭지(숏폼 이용률 58.6%, 원작 시청 이행 11.3%). kocca.kr/n_content/2026/kocca_vol39/sub_3_1.html
4. 아시아경제. 문화체육관광부·한국콘텐츠진흥원 『2025 콘텐츠 이용행태 조사』 보도(전국 10세 이상 6,554명). 2025. 12. 15. view.asiae.co.kr/article/2025121510582925254
5. Oxford University Press. 「'Brain rot' named Oxford Word of the Year 2024」. 2024. 12. 2. corp.oup.com/news/brain-rot-named-oxford-word-of-the-year-2024/
6. Merriam-Webster. 「2025 Word of the Year: Slop」. merriam-webster.com/wordplay/word-of-the-year-2025
7. Shifman, Limor. "Memes in a Digital World: Reconciling with a Conceptual Troublemaker." *Journal of Computer-Mediated Communication* 18(3), 2013, pp. 362–377. doi:10.1111/jcc4.12013
8. Zulli, Diana, and David James Zulli. "Extending the Internet Meme: Conceptualizing Technological Mimesis and Imitation Publics on the TikTok Platform." *New Media & Society* 24(8), 2022, pp. 1872–1890. doi:10.1177/1461444820983603
9. Harper, Paula Clare. "'Use This Sound'." *The Oxford Handbook of Pop Music*. Oxford University Press, 2026, pp. 604–621. doi:10.1093/9780197760284.003.0041
10. Boeker, Maximilian, and Aleksandra Urman. "An Empirical Investigation of Personalization Factors on TikTok." *Proceedings of the ACM Web Conference 2022 (WWW '22)*, 2022, pp. 2298–2309. doi:10.1145/3485447.3512102
11. Vombatkere, Karan, Sepehr Mousavi, Savvas Zannettou, Franziska Roesner, and Krishna P. Gummadi. "TikTok and the Art of Personalization: Investigating Exploration and Exploitation on Social Media Feeds." *Proceedings of the ACM Web Conference 2024 (WWW '24)*, 2024, pp. 3789–3797. doi:10.1145/3589334.3645600
12. Ibrahim, Hazem, et al. "Systematic partisan content skews in TikTok during the 2024 US elections." *Nature* 654(8120), 2026, pp. 1004–1011. doi:10.1038/s41586-026-10447-1
13. Weng, Lilian, Alessandro Flammini, Alessandro Vespignani, and Filippo Menczer. "Competition among memes in a world with limited attention." *Scientific Reports* 2, 335, 2012. doi:10.1038/srep00335
14. Lorenz-Spreen, Philipp, Bjarke Mønsted, Philipp Hövel, and Sune Lehmann. "Accelerating dynamics of collective attention." *Nature Communications* 10, 1759, 2019. doi:10.1038/s41467-019-09311-w
15. Ford, Trenton W., Rachel Krohn, and Tim Weninger. "Competition Dynamics in the Meme Ecosystem." *ACM Transactions on Social Computing* 6(3–4), 2023, pp. 1–19. doi:10.1145/3596213
16. Dawkins, Richard. *The Selfish Gene*. Oxford University Press, 1976.
17. Chung, Jae-Yup. "The Growth of the Korean Short-Form Content Industry, Consumer Behavior, and Future Prospects: An Industrial, Psychological, and Technological Perspective." *The e-Business Studies* 26(3), 2025, pp. 3–23. doi:10.20462/tebs.2025.6.26.3.3
18. 조세진·한혜원. 「숏폼 플랫폼 기반 디지털 밈의 생성 구조 연구: 틱톡의 챌린지 밈을 중심으로」. 『한국콘텐츠학회논문지』 24(8), 2024, pp. 130–140. doi:10.5392/jkca.2024.24.08.130
19. TikTok. "How TikTok recommends videos #ForYou." TikTok Newsroom, 2020. 6. 18. newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you
20. Bhandari, Aparajita, and Sara Bimo. "Why's Everyone on TikTok Now? The Algorithmized Self and the Future of Self-Making on Social Media." *Social Media + Society* 8(1), 2022. doi:10.1177/20563051221086241
21. 컨슈머인사이트 이동통신 기획조사 제41차(2025년 상반기, 만 14세 이상 3,151명), 지디넷코리아 보도 「숏폼 한 번 보면 20분 넘게…주로 유튜브로 시청」. 2025. 8. 17. v.daum.net/v/20250817073212400
22. 헤럴드경제(미주). 한국언론진흥재단·한국갤럽 『2025 10대 청소년 미디어 이용 조사』(2,674명) 보도. 2026. 1. 7. heraldk.com/article/2026010705300002778
23. Pew Research Center. "Teens, Social Media and AI Chatbots 2025." 2025. 12. 9. pewresearch.org/internet/2025/12/09/teens-social-media-and-ai-chatbots-2025/
24. Tubefilter. 유튜브 쇼츠 하루 평균 2,000억 회 재생(칸 라이언즈 닐 모핸 발언) 보도. 2025. 6. 18. tubefilter.com/2025/06/18/youtube-shorts-200-billion-daily-views-google-veo-3-ai-neal-mohan/
25. Salles, Julia. "Affect and prediction in short-video social media recommendation algorithm: TikTok and the missing half-second." *New Media & Society* 28(10), pp. 5093–5111. doi:10.1177/14614448251385086
26. Zeng, Jing, and Crystal Abidin. "'#OkBoomer, time to meet the Zoomers': studying the memefication of intergenerational politics on TikTok." *Information, Communication & Society* 24(16), 2021, pp. 2459–2481. doi:10.1080/1369118X.2021.1961007
27. Abidin, Crystal. "Mapping Internet Celebrity on TikTok: Exploring Attention Economies and Visibility Labours." *Cultural Science Journal* 12(1), 2020, pp. 77–103. doi:10.5334/csci.140
28. Turvy, Alex. "Comparing TikTok and Instagram's sociotechnical environments for cultural production." *Platforms & Society* 2, 2025. doi:10.1177/29768624251359796
29. Klug, Daniel, Ella Steen, and Kathryn Yurechko. "How Algorithm Awareness Impacts Algospeak Use on TikTok." *Companion Proceedings of the ACM Web Conference 2023*, 2023, pp. 234–237. doi:10.1145/3543873.3587355
30. Klug, Daniel, Yiluo Qin, Morgan Evans, and Geoff Kaufman. "Trick and Please. A Mixed-Method Study On User Assumptions About the TikTok Algorithm." *13th ACM Web Science Conference 2021*, 2021, pp. 84–92. doi:10.1145/3447535.3462512
31. Taylor, Samuel Hardman, and Yuchi Anthony Chen. "The lonely algorithm problem: the relationship between algorithmic personalization and social connectedness on TikTok." *Journal of Computer-Mediated Communication* 29(5), 2024, zmae017. doi:10.1093/jcmc/zmae017
32. Kang, Hyunjin, and Chen Lou. "AI agency vs. human agency: understanding human–AI interactions on TikTok and their implications for user engagement." *Journal of Computer-Mediated Communication* 27(5), 2022, zmac014. doi:10.1093/jcmc/zmac014
33. Lee, Kangwoo, and Hun Kim. "The Influence of Perception of Re-edited Short-form Video Content on Resistance Intention Toward Original Content: Focusing on Motivation, Substitution and Complementarity, Innovation, and Norms." 『한국방송학보』 39(1), 2025, pp. 97–139. doi:10.22876/kab.2025.39.1.003
34. Baek, Ji-hye, and Hun Kim. "Does the Use of Re-edited Short-form Drama Content Promote Viewing of Full-length Dramas?" 『방송통신연구』 133호, 2026, pp. 89–124. doi:10.22876/kjbtr.2025..133.003
35. Coscia, Michele. "Competition and Success in the Meme Pool: A Case Study on Quickmeme.com." *Proceedings of the International AAAI Conference on Web and Social Media* 7(1), 2013, pp. 100–109. doi:10.1609/icwsm.v7i1.14385
36. Jackson, Fiona. 지브리풍 이미지 유행과 OpenAI의 생존 작가 화풍 거절 추가 보도. eWeek, 2025. 3. 27. eweek.com/news/openai-studio-ghibli-ai-art-copyright/
37. CNBC. 「OpenAI shutters short-form video app Sora as company reels in costs」. 2026. 3. 24. cnbc.com/2026/03/24/openai-shutters-short-form-video-app-sora-as-company-reels-in-costs.html
38. Dictionary.com. 「Word of the Year 2025: 67」. 2025. 10. 28. dictionary.com/e/word-of-the-year-2025/
39. Clover, Juli. 「TikTok Adds Toggle to Limit AI Content in For You Feed」. MacRumors, 2025. 11. 19. macrumors.com/2025/11/19/tiktok-ai-content-limits/
40. KSL.com. 「Australia social media ban hits 4.7 million teen accounts in first month」(호주 인터넷 규제기관 발표 보도). 2026. 1. 15. ksl.com/article/51433618
41. MacRumors. 「TikTok Avoids US Ban as Joint Venture Deal Officially Closes」. 2026. 1. 23. macrumors.com/2026/01/23/tiktok-avoids-us-ban-deal-officially-closes/
42. European Commission. 「Commission preliminarily finds TikTok's addictive design in breach of the Digital Services Act」. 2026. 2. 6. digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-tiktoks-addictive-design-breach-digital-services-act
43. Ta, Na, Fang Jiao, Cong Lin, and Cuihua Shen. "A computational analysis of the platformization of music: comparing hit songs on TikTok and Spotify." *Information, Communication & Society* 29(3), pp. 1041–1059. doi:10.1080/1369118X.2025.2539297
44. Winkler, Daniel, Christian Hotz-Behofsits, Nils Wlömert, Dominik Papies, and Jūra Liaukonytė. "Does TikTok promote or cannibalize music streaming? Estimands and identification with heavy-tailed outcomes." *Quantitative Marketing and Economics* 24(1), 2026, article 10. doi:10.1007/s11129-026-09312-2
45. 손봉석. 「틱톡에서 발견하는 음악, 듣고 즐기고 공유하며 독자적 차트 형성」. 스포츠경향, 2024. 11. 12. sports.khan.co.kr/article/202411122305003
46. 헤럴드경제(미주). 「로제, 틱톡 '2025 올해의 음악' 국내 1위·글로벌 6위」. 2025. 12. 25. heraldk.com/article/2025122502073960696
47. Daily Dot. 카피잉(Kapwing) 유튜브 AI 슬롭 조사 보도. 2026. 1. 7. dailydot.com/news/youtube-ai-slop-study/
48. Gross, Eduard Claudiu, and Alicia J.M. Colson. "AI-Slop and Political Propaganda: The Role of AI-Generated Content in Memes and Influence Campaigns." *EON* 6(3), 2025, pp. 289–298. doi:10.56177/eon.6.3.2025.art.1
49. 매일신문. 「14세 미만 SNS 못 쓴다?…무한스크롤·추천도 막는다」. 2026. 11. 8. imaeil.com/page/view/2026110807355756594
50. 아시아경제. 「"SNS에 방치된 아이들, 이대로 둘 수 없어"…與의원 5인, 청소년 SNS 보호법 팔 걷었다」. 2026. 12. 2. view.asiae.co.kr/article/2026120216170554799
51. 데일리안. 「"광고 등 유료방송 규제 푼다"…청소년 SNS·플랫폼 규제도 속도 [방미통위 업무보고]」. 2026. 7. 16. dailian.co.kr/news/view/1667400/
52. YTN. 「14세 미만 SNS 가입 제한? 한국도 시작한 '10대 SNS 중독 규제'」. 2026. 8. 3. ytn.co.kr/_ln/0545_202608031530012454
53. Solarova, Sara, et al. "The DSA's Blind Spot: Algorithmic Audit of Advertising and Minor Profiling on TikTok." *ACM Conference on Fairness, Accountability, and Transparency (FAccT 2026)*, 2026, pp. 4811–4835. doi:10.1145/3805689.3812355
54. Bekavac, Luka Jure Lars, et al. "Scrutinizing Systemic Risks in Personalized Recommender Systems Through Sock-Puppet Auditing of VLOPs." *ACM Transactions on Recommender Systems* 5(1), 2026, pp. 1–47. doi:10.1145/3795516

=== en
<p class="kw"><span>Keywords</span> short-form video, memes, challenges, recommendation feed, algorithm audit, remix, spillover to music, meme lifespan, AI-generated video, youth protection rules</p>

## I. Introduction

### 1. The problem

In June 2026 the Reuters Institute for the Study of Journalism (hereafter the Reuters Institute) published its *Digital News Report 2026*, and for the first time social media and video networks became the largest online gateway to news. Across 48 markets and 97,520 respondents, 54% used them for news, ahead of news sites and apps at 51%. Television stood at 52%.[^1] Seventy-seven percent watched online news video every week. The institute's 2025 report had already shown that the share watching news in social video each week rose from 52% in 2020 to 65% in 2025.[^2]

Korea follows the same line. In the *2025 Content Usage Survey* of the Ministry of Culture, Sports and Tourism and the Korea Creative Content Agency (hereafter KOCCA), which interviewed 6,554 people aged 10 and over, 58.6% said they watched short-form video, and YouTube Shorts was the platform named most often, at 93.4%.[^3][^4] In this article short-form video means vertical video of about a minute or less.

While use grew, the culture those clips carry changed character. Oxford University Press chose "brain rot" as its 2024 word of the year. It means the supposed decline of a person's mind from consuming low-quality online content, and its use rose 230% between 2023 and 2024.[^5] In 2025 Merriam-Webster chose "slop," low-quality digital content produced in quantity with artificial intelligence (AI).[^6]

The twelve months from December 2025 brought a run of actions aimed at the design of the flow itself. Australia banned accounts for children under 16 on 10 December 2025. In January 2026 TikTok's US business moved into a new joint venture whose recommendation algorithm is to be retrained on US user data. In February the European Commission (hereafter the Commission) issued a preliminary finding that TikTok's infinite scroll and autoplay amount to addictive design. In March OpenAI closed its AI video app Sora. In Korea a youth social media bill was discussed after the July presidential work report, and on 2 December five ruling-party lawmakers called for legislation.

So the question is timely. By what route does one short clip reach millions of strangers, which clips become memes through copying and variation, how soon do they vanish, and which part of that route are people now trying to change?

### 2. Research questions

The central question is this.

> [Question] By what structure do memes spread and disappear in short-form feeds, and how are AI-generated material and regulation in 2025 and 2026 changing that structure?

It divides into three.

1. How do the recommendation feed and platform design choose videos and encourage imitation?
2. How short have meme lifespans become, and how does popularity in short video move into other markets such as music?
3. What has AI-made video added to this circulation, and which part do national rules target?

Chapter II sets out concepts and Chapter III the state of use. Chapters IV to VI cover recommendation and imitation, meme lifespan, and spillover to music and goods. Chapter VII is about AI-made memes, Chapter VIII the issues at the end of 2026, and Chapter IX an outlook.

### 3. Method and scope

This is a literature study. Its frame draws on three bodies of work: humanities and social science research on memes and TikTok's culture of imitation,[^7][^8][^9] audit studies that probe recommendation algorithms with fake accounts,[^10][^11][^12] and studies that model meme lifespans and collective attention with data.[^13][^14][^15]

The empirical material is official statistics, institutional reports, platforms' public documents, and press coverage of government and National Assembly records. Use comes from the Reuters Institute, the Pew Research Center and KOCCA; regulation comes from the Commission's press release and reports on Korean government and parliamentary announcements. Where a figure reached us only through press coverage, the note names the outlet.

The design has limits. Platforms do not release their viewing and recommendation logs, so how recommendation works is read through audit studies that observe from outside with created accounts. Definitions of short-form video and survey wording differ between institutions, so figures cannot be set side by side directly. Much of the academic work on TikTok studies US and English-language users and does not carry over to Korea without care. Where few studies measure a thing inside TikTok itself, as with meme lifespans, the article borrows the structure from research on Reddit and Twitter and says so in the text.

## II. Concepts and earlier research

> [Question] Which concepts have scholars used to read memes, short video and recommendation feeds?

### 1. Memes

Richard Dawkins coined "meme" in *The Selfish Gene* in 1976. Just as genes copy from body to body, he argued, a tune, a catchphrase or a way of dressing copies from mind to mind, and the unit deserved a name.[^16] The word later found a new use online. Limor Shifman proposed treating a digital meme as a group of similar variants, not a single video or picture, and offered a way to analyse the members of such a group along three dimensions: content, form and stance.[^7] Content is what is said, form is how it is made, and stance is the distance its maker keeps from the content. On this view whether a clip is a meme depends on its relation to the other clips made after it.

<aside class="term"><b>Meme</b> A unit of culture that people copy, alter and pass on. It refers less to one video than to the stream of variants that resemble it: a challenge dance, a sound that catches on, a caption template in which only the words change.</aside>

### 2. Short-form video and challenges

Short-form video is video of under a minute.[^17] In a 2025 paper on the Korean industry, Chung Jae-Yup named mobile technology, the spread of 5G and AI, and the rise of the creator economy as drivers, and noted that as MZ-generation consumption shifts to short form, attention deficits and content fatigue appear alongside it.[^17]

Korean scholarship has already linked short-form video and memes. Jo Se-Jin and Han Hye-Won defined short-form video in a 2024 paper as video that becomes a digital meme through imitating, copying and altering an original, and analysed hashtags as a self-production system that drives the process.[^18] A challenge is a format built to push that imitation. Someone sets a movement, caption or sound, and users film it again with their own faces and places.

Diana Zulli and David James Zulli took the idea further. They argued that TikTok is designed to encourage imitation and replication in its sign-up and default pages, its icons and editing features, and its norms for making videos, and they called the resulting form of connection "imitation publics."[^8] An imitation public gathers through copying the same form, whereas a classic public gathers by exchanging views. This is the central concept of the article.

### 3. The recommendation feed

A recommendation algorithm is a set of rules that reads a user's recorded actions and picks the next video. A short-form app opens straight onto videos that this rule has chosen, one at a time, and users meet videos from people they never followed on the same screen.

In June 2020 TikTok published how its For You feed recommends. User actions come first: likes, shares, follows, comments and what the user posts. Video information such as captions, sounds and hashtags comes second, and settings such as language, country and device third. Strong signals such as finishing a long video weigh more than weak ones. TikTok said it avoids showing the same sound or creator twice in a row, and mixes in videos outside a user's stated interests on purpose. It said follower count is not a direct factor.[^19]

When the centre of the feed moves from friends and subscriptions to the algorithm's judgement, the way users present themselves changes. In a walkthrough of the app and 14 interviews, Aparajita Bhandari and Sara Bimo found three themes: awareness of the algorithm, content without context, and self-creation across platforms. They named the result "the algorithmized self."[^20] It is why, in short-form circulation, the poster, the algorithm and the viewer cannot be treated apart.

## III. The state of use

> [Question] On which platforms, and how much, do Korean and overseas users watch short video?

### 1. Korea

In the KOCCA survey, YouTube Shorts is the platform short-form users reach for most. Use stood at 93.4% for Shorts, 30.9% for Instagram Reels, 21.1% for TikTok and 6.7% for Naver Clip. The total passes 100%, so respondents could name several.[^4] Much international research puts TikTok at the centre, but in Korea the most widely used platform is Shorts. The route by which memes spread in Korea probably passes largely through Shorts.

<figure class="chart" id="fig1">
<figcaption><b>Figure 1</b> Use of short-form platforms in Korea (%)</figcaption>
<div class="bars" role="img" aria-label="YouTube Shorts 93.4, Instagram Reels 30.9, TikTok 21.1, Naver Clip 6.7">
<div class="br hi"><span class="bl">YouTube Shorts</span><span class="bt"><i style="width:93.4%" title="93.4%"></i></span><b>93.4</b></div>
<div class="br"><span class="bl">Instagram Reels</span><span class="bt"><i style="width:30.9%" title="30.9%"></i></span><b>30.9</b></div>
<div class="br"><span class="bl">TikTok</span><span class="bt"><i style="width:21.1%" title="21.1%"></i></span><b>21.1</b></div>
<div class="br"><span class="bl">Naver Clip</span><span class="bt"><i style="width:6.7%" title="6.7%"></i></span><b>6.7</b></div>
</div>
<p class="src">Source: Ministry of Culture, Sports and Tourism and KOCCA, 2025 Content Usage Survey (6,554 people aged 10 and over, interviews). Multiple answers allowed. Bars end at 100%.[^3][^4]</p>
</figure>

Other surveys show the same order. In Consumer Insight's first-half 2025 survey of 3,151 people aged 14 and over, the platforms people mainly used for short-form video were YouTube Shorts at 75%, Instagram Reels at 43%, TikTok at 20% and Naver Clip at 17%, with up to three choices allowed. People who started short-form video watched 21 minutes on average at a sitting.[^21] Among teenagers the order changes. The Korea Press Foundation, commissioning Gallup Korea, surveyed 2,674 students from fourth grade to twelfth between June and September 2025. They watched online video 200.6 minutes a day, and the platform they used most was Instagram Reels at 37.2%, then YouTube at 35.8%, YouTube Shorts at 16.5% and TikTok at 8.0%.[^22] The two surveys differ in sample and wording and cannot be compared directly. Still, Shorts is named most by adults, Reels by teenagers, and TikTok's share is small in both.

Users said they watch short-form video because it is short enough to be no burden (76.0%), to see only the fun parts (51.4%), and because of the recommendation algorithm (47.0%).[^4] That nearly half name the algorithm deserves notice. It suggests that users have grown used to watching what the feed brings them.

<figure class="chart" id="fig2">
<figcaption><b>Figure 2</b> Reasons for watching short-form video (%)</figcaption>
<div class="bars" role="img" aria-label="Short enough to be no burden 76.0, only the fun parts 51.4, recommendation algorithm 47.0">
<div class="br"><span class="bl">Short, no burden</span><span class="bt"><i style="width:76%" title="76.0%"></i></span><b>76.0</b></div>
<div class="br"><span class="bl">Only the fun parts</span><span class="bt"><i style="width:51.4%" title="51.4%"></i></span><b>51.4</b></div>
<div class="br hi"><span class="bl">The algorithm</span><span class="bt"><i style="width:47%" title="47.0%"></i></span><b>47.0</b></div>
</div>
<p class="src">Source: Ministry of Culture, Sports and Tourism and KOCCA, 2025 Content Usage Survey. The top three answers only. Bars end at 100%.[^4]</p>
</figure>

Edited cuts of variety shows came first at 62.1%, followed by drama cuts (38.1%), life and information (36.9%), news and current affairs (31.8%) and film cuts (29.3%).[^4] The first, second and fifth items are all clips cut from existing broadcasts and films and put back together. In Korea, scenes lifted from the original circulate as raw material for memes almost as much as newly filmed video does.

Of short-form users, 33.3% opened a shopping link in a video, and 31.4% of them bought.[^4] That shows short video also works as a channel to purchase. Continuing to the original is rarer. In material KOCCA compiled, the share that went on to watch the original content was only 11.3%.[^3]

### 2. Abroad

Overseas data point the same way. In the Reuters Institute's 2025 report the share watching news in social video each week rose from 52% in 2020 to 65% in 2025, and the share watching news in video of any kind rose from 67% to 75%.[^2] The 2026 report listed the platforms used for news as Facebook 43%, YouTube 34%, Instagram 26% and TikTok 20%. TikTok's use for news was 10% in the US and 7% in the UK, while in Thailand and Kenya it passed half.[^1] Set beside the Korean ranking, the format is shared but the central platform varies from country to country.

<figure class="chart" id="fig3">
<figcaption><b>Figure 3</b> Share watching news video each week, 2020 and 2025 (average of 48 markets, %)</figcaption>
<div class="bars" role="img" aria-label="Social video 52 in 2020, 65 in 2025. Video of any kind 67 in 2020, 75 in 2025">
<div class="br"><span class="bl">Social video 2020</span><span class="bt"><i style="width:52%" title="52%"></i></span><b>52</b></div>
<div class="br hi"><span class="bl">Social video 2025</span><span class="bt"><i style="width:65%" title="65%"></i></span><b>65</b></div>
<div class="br"><span class="bl">Any video 2020</span><span class="bt"><i style="width:67%" title="67%"></i></span><b>67</b></div>
<div class="br hi"><span class="bl">Any video 2025</span><span class="bt"><i style="width:75%" title="75%"></i></span><b>75</b></div>
</div>
<p class="src">Source: Reuters Institute, Digital News Report 2025. Bars end at 100%.[^2]</p>
</figure>

Teenagers use these apps more often still. The Pew Research Center asked 1,458 US teens aged 13 to 17 between 25 September and 9 October 2025. Daily use was 61% for TikTok, 55% for Instagram and 46% for Snapchat, and YouTube was about three-quarters. Use "almost constantly" was 21% for TikTok, 12% each for Instagram and Snapchat, and about one in five for YouTube.[^23]

<figure class="chart" id="fig4">
<figcaption><b>Figure 4</b> Platform use by US teens, 2025 (%)</figcaption>
<div class="bars" role="img" aria-label="TikTok daily 61, almost constantly 21. Instagram daily 55, almost constantly 12. Snapchat daily 46, almost constantly 12. YouTube daily about 75, almost constantly about 20">
<div class="br"><span class="bl">YouTube daily</span><span class="bt"><i style="width:75%" title="about three-quarters"></i></span><b>≈75</b></div>
<div class="br hi"><span class="bl">YouTube almost constantly</span><span class="bt"><i style="width:20%" title="about one in five"></i></span><b>≈20</b></div>
<div class="br"><span class="bl">TikTok daily</span><span class="bt"><i style="width:61%" title="61%"></i></span><b>61</b></div>
<div class="br hi"><span class="bl">TikTok almost constantly</span><span class="bt"><i style="width:21%" title="21%"></i></span><b>21</b></div>
<div class="br"><span class="bl">Instagram daily</span><span class="bt"><i style="width:55%" title="55%"></i></span><b>55</b></div>
<div class="br hi"><span class="bl">Instagram almost constantly</span><span class="bt"><i style="width:12%" title="12%"></i></span><b>12</b></div>
<div class="br"><span class="bl">Snapchat daily</span><span class="bt"><i style="width:46%" title="46%"></i></span><b>46</b></div>
<div class="br hi"><span class="bl">Snapchat almost constantly</span><span class="bt"><i style="width:12%" title="12%"></i></span><b>12</b></div>
</div>
<p class="src">Source: Pew Research Center, survey of 1,458 US teens aged 13 to 17 (25 Sept. to 9 Oct. 2025). The report words YouTube only as "about three-quarters" and "about one in five," so approximate values (≈) are shown. Bars end at 100%.[^23]</p>
</figure>

At the Cannes Lions festival in June 2025 YouTube said Shorts averages more than 200 billion views a day. YouTube reportedly counts every Shorts feed impression as a view, so the number is not measured the same way as views on other platforms.[^24] It still gives a sense of the exposure one format on one platform produces in a day.

Read together, these figures describe two layers of short-form circulation. In one, a few platforms with the longest time spent distribute videos by recommendation. In the other, the platform people use varies by country and age. The same meme reaches a Korean adult through Shorts, a Korean teenager through Reels, and a US teenager through TikTok and YouTube. Which platform changes its recommender decides which generation is affected, and the regulation discussed later splits along platform lines for that reason.

## IV. How circulation is built

> [Question] How do the feed and the app's design spread memes?

### 1. What the feed looks at

Even when a platform publishes its principles, how its recommender behaves is hard to check from outside. Researchers therefore create many fake accounts, give them set behaviours, and record how the feed changes.

<aside class="term"><b>Sock-puppet audit</b> A method in which researchers create accounts that look like real users, have them behave in set ways in the same app, and record what appears in the feed, in order to infer how the algorithm works. It is used when real users' records cannot be seen.</aside>

In a 2022 audit, Maximilian Boeker and Aleksandra Urman showed that the access language and location, the follow and like functions, and how long a user watches a video all change what is recommended. The follow had the strongest influence, followed by the like and the viewing rate.[^10] In 2024 Karan Vombatkere and colleagues built a framework that labels each item in a feed as exploiting the user's interests or exploring new ones, and found that watch time, likes and follows drive personalisation.[^11] The mix of exploitation and exploration that TikTok described in its own words was thus measured from outside.

Julia Salles argued in 2025 that TikTok's success lies in joining predictive accuracy with serendipitous discovery.[^25] A feed guesses what a user will like and misses on purpose now and then. In my reading, the miss is an entry point for memes. Users meet a video they never looked for and may move on to copying its form.

In political content, the feed nearly stands in for the user's choice. In a 2026 paper in *Nature*, Hazem Ibrahim and colleagues ran 323 audit experiments on TikTok with fake accounts that first watched Democratic or Republican videos during 27 weeks of the 2024 US campaign and gathered more than 280,000 recommendations. Accounts seeded with Republican content received about 11.5% more co-partisan content than Democratic-seeded accounts, and Democratic-seeded accounts saw about 7.5% more cross-partisan content.[^12] The authors chose TikTok because its For You feed is filled almost entirely by algorithmic recommendation, leaving users little room to intervene. Non-political content such as memes passes through the same recommender.

### 2. Design that makes copying easy

Once recommendation puts a video in front of strangers, design lowers the bar for copying. TikTok has a "Use this sound" function that takes the sound from a video and lets a user film a new one.[^8] Paula Clare Harper treats TikTok as a platform where music sits at the centre of corporate promotion and of the interface, and calls the way users gather to make and spread music "viral musicking." Her argument is that once this collective creation became legible and audible to industry, new intermediaries and incentive structures entered music-making.[^9]

Imitation does not stop at play. Jing Zeng and Crystal Abidin hold that TikTok champions virality and encourages memetic remixes, and they analysed how meme videos in lip-sync and dance forms carried the generational conflict of "OK Boomer."[^26] Abidin had already shown in 2020 that app features produce an attention economy and "visibility labour," the work done to be seen.[^27]

Even in the same vertical format, platforms differ in their climate of imitation. In a 2025 paper Alex Turvy compared TikTok's and Instagram's public documents and app features, and found that each handles authenticity, creativity, community and discovery differently, producing different cultures of creation.[^28] It is common for a meme to change form when it crosses platforms, and these differences help explain it.

Awareness of the algorithm changes language as well. In 2023 Daniel Klug and colleagues reported that TikTok creators use "algospeak," swapping words to avoid takedowns or reduced reach. It spares them unjust penalties, but often gets in the way of good content.[^29] Some of the respelling and coded slang seen in memes probably came from this avoidance of moderation.

<p class="tcap" id="tab1"><b>Table 1</b> How one short video becomes a meme</p>

| Step | What happens | Research basis |
|---|---|---|
| 1 Exposure | The feed mixes exploitation and exploration and shows an unfamiliar video | TikTok's public explanation, Vombatkere et al. |
| 2 Response | Strong signals such as finishing, follows and likes raise the next exposure | Boeker and Urman, Klug et al. |
| 3 Imitation | Others film it again with the same sound, movement or caption template | Zulli and Zulli, Jo and Han |
| 4 Variation | A new sound and context change the meaning | Zeng and Abidin |
| 5 Re-editing | Scenes from broadcasts and films are cut and recombined into edits | KOCCA survey, Lee and Kim |
| 6 Spillover | Some of it moves to a song, a product or the original | Harper, Winkler et al. |

<p class="src">Source: a schematic by the author, arranging the studies cited in the text into steps. The order follows the flow the studies describe, and not every meme passes through all six steps.</p>

### 3. How users read the algorithm

Users make videos while guessing how the algorithm moves. In 2021 Klug and colleagues interviewed 28 TikTok users and found that they believed reactions to a video, posting time and piling up hashtags decide exposure. They then analysed 300,617 videos from the trending section. More comments, likes and shares raised the chance of reaching the trending section, and so did posting at certain times. The belief that piling up trending hashtags helps was not supported.[^30] Some of what users believe is right and some is wrong, and both circulate.

The algorithm is not only alien to users. In two preregistered studies, a survey and a two-week diary, Samuel Hardman Taylor and Yuchi Anthony Chen found that the more users felt the For You feed showed them positive content tied to their identity, the higher their sense that the algorithm responds to them, and the higher that sense, the higher their social connectedness.[^31] The result runs against the common view that algorithms damage connection. In interviews by Hyunjin Kang and Chen Lou, users accepted personalisation while deliberately steering the algorithm toward their own tastes.[^32]

### 4. A second circulation through re-editing

Korean short-form video holds many clips cut from existing broadcasts and films. Variety-show cuts accounted for 62.1% and drama cuts for 38.1%.[^4] Two studies look at how such re-edited video relates to the original.

Kangwoo Lee and Hun Kim surveyed users who had seen both originals and re-edits. The perception that re-edited video substitutes for or complements the original, its cost advantage, and group norms each significantly affected the intention to resist the original, and group norms explained the most.[^33] Ji-hye Baek and Hun Kim reported in 2026 that satisfaction with re-edited short-form drama affects the intention to watch the full drama, and they pointed to a possible complementary use of the two.[^34] The studies differ in sample and items and cannot be compared directly. Together they show that re-editing can push viewers away from the original or draw them toward it.

## V. Meme lifespans

> [Question] How long does a meme that has spread survive?

### 1. Limited attention and shrinking lives

Studies that measure directly how long memes live lie mostly outside TikTok. Reading their structure first makes it easier to interpret what happens in short video.

Lilian Weng and colleagues built a model in 2012 in *Scientific Reports* of a world where people can attend to only part of the information they receive. In it a few memes go viral and most do not, and popularity and persistence vary hugely among memes. Competition for attention and the structure of the network explained that variation without assuming that some ideas have greater intrinsic value, and the predictions matched Twitter data.[^13] The success of a given meme may owe much to its competition for attention with other content at the same moment, and not only to how funny it is.

The structure of a short-form feed resembles this assumption. One video fills the screen at a time, a swipe brings the next, and a user's time in a day is fixed. A new video competes with earlier ones for that time. Each meme that breaks through pushes others out.

Philipp Lorenz-Spreen and colleagues showed in 2019 in *Nature Communications*, using decades of data from many domains, that the rise in collective attention to cultural items has steepened and its duration has shortened. Their model attributes this to rising production and consumption, which exhaust attention faster.[^14] In 2023 Trenton Ford and colleagues analysed Reddit memes as an ecosystem. The number of memes over a decade scaled almost exactly with the total content created, meme diversity fell slightly at the community level, and the average meme lifespan decreased dramatically. They read this as evidence of fiercer competition for limited attention.[^15] Earlier, in 2013, Michele Coscia described statistically the traits that make a meme succeed, using hundreds of memes and thousands of their implementations from the Quickmeme site.[^35]

Linked together, the last two studies say that as content grows, attention is spent faster and memes multiply and vanish sooner. Short-form video, with its low bar to posting and a feed that keeps serving new items, is presumably where this pressure is strongest. These studies did not, however, measure the lifespan of one TikTok sound or one challenge. How much meme lifespans in short video have shortened can be stated in numbers only when the same methods are applied to TikTok data.

### 2. Memes and events, 2024 to 2026

Setting the memes of the last two years on a timeline gives a feel for lifespan.

<p class="tcap" id="tab2"><b>Table 2</b> Main events around short video and memes, December 2024 to December 2026</p>

| When | Event | Kind |
|---|---|---|
| 2 Dec 2024 | Oxford names "brain rot" word of the year (use up 230%)[^5] | Vocabulary |
| Around 25 Mar 2025 | ChatGPT image generator sets off Ghibli-style photos; OpenAI reportedly adds a refusal for living artists' styles[^36] | Meme, policy |
| Jun 2025 | YouTube Shorts averages 200 billion views a day[^24] | Scale |
| Late Sep 2025 | AI video app Sora launches, 1 million downloads in under five days[^37] | Service |
| 28 Oct 2025 | Dictionary.com names "67" word of the year[^38] | Meme, vocabulary |
| 19 Nov 2025 | TikTok announces a control to see less AI content and tests an invisible watermark[^39] | Policy |
| 10 Dec 2025 | Australia's under-16 social media ban takes effect[^40] | Regulation |
| Mid-Dec 2025 | Merriam-Webster names "slop" word of the year[^6] | Vocabulary |
| 23 Jan 2026 | TikTok US joint venture announced, recommender to be retrained on US data[^41] | Ownership |
| 6 Feb 2026 | Commission preliminarily finds TikTok's addictive design breaches the Digital Services Act[^42] | Regulation |
| 24 Mar 2026 | OpenAI announces Sora's shutdown[^37] | Service |
| Jul to Dec 2026 | Korea debates youth social media rules (see Table 3) | Regulation |

<p class="src">Source: official documents and reports in the note at the end of each row.</p>

Ghibli-style photos filled feeds soon after the ChatGPT image generator arrived around 25 March 2025, and OpenAI was reported to have set its system card to refuse requests in the style of living artists.[^36] "67" is said to come from Skrilla's song "Doot Doot (6 7)," was spread by basketball players and the "67 Kid," and searches for it rose more than sixfold after June, according to the dictionary site.[^38] Its meaning is unclear, and it is used as an answer to almost any question.

### 3. Reading lifespan

The three cases share a trait: the format is easy to make and easy to copy. A Ghibli-style conversion took one photo and one line of request, and "67" could be copied with one hand gesture. The more variations a user can make without effort, the faster a meme spreads and the sooner the feed makes everything look alike. In the light of Weng's model and Ford's results, my reading is that what spreads easily also saturates easily. It does not mean that the lifespan of any individual meme was measured. It means that the cases in public data point the same way.

Variation changes how a life runs. The dictionary site listed "six-sendy" and "41" as spinoffs of "67."[^38] When users keep altering the same template, one large fad breaks into several small ones that carry on. In Shifman's frame, the variation keeps content and form and changes only the stance. This too is my reading, and whether the splitting actually lengthens life can be checked only with time-series data.

## VI. The route into music and goods

> [Question] How far does popularity won in short video carry over to music and goods?

### 1. The top 10% of songs take 96% of TikTok creations

Music is where short video's popularity most clearly moves into another market. As Harper notes, TikTok is a platform with music at the centre of its corporate promotion and its screen. When videos using the same sound pile up, the play of unnamed users lifts a song's recognition. She finds that among such collective creations, odd novelty pieces often gain great emotional resonance.[^9]

Na Ta and colleagues collected two years of daily hit-song charts from TikTok and Spotify and analysed how the hits differ and how each platform influences the other. Major-label share, genre and content features differed clearly between the hits of the two platforms, and there was some evidence that popularity on Spotify can precede popularity on TikTok.[^43] In some cases the order runs opposite to the common belief that a song rises on TikTok and then moves to Spotify.

The strongest evidence came from a contract dispute. Studies that used Universal Music Group's (hereafter UMG) withdrawal of its catalogue from TikTok as a natural experiment reached different conclusions on whether TikTok promotes or cannibalises streaming. Daniel Winkler and colleagues showed in 2026 that the difference arises from how the effect is specified. They found that removing TikTok access lowers aggregate Spotify demand for UMG titles, that the loss falls on viral songs, and that the long tail shows little meaningful change. The 2025 US TikTok outage gave the same result, and lost TikTok exposure cut playlist inclusion, stretching the fall in demand. In the authors' data the top 10% of songs accounted for 96% of TikTok creations and 76% of Spotify streams.[^44]

<figure class="chart" id="fig5">
<figcaption><b>Figure 5</b> Share held by the top 10% of songs (%)</figcaption>
<div class="bars" role="img" aria-label="TikTok video creations 96, Spotify streams 76">
<div class="br hi"><span class="bl">TikTok creations</span><span class="bt"><i style="width:96%" title="96%"></i></span><b>96</b></div>
<div class="br"><span class="bl">Spotify streams</span><span class="bt"><i style="width:76%" title="76%"></i></span><b>76</b></div>
</div>
<p class="src">Source: data analysed by Winkler et al. (study of UMG's withdrawal). Bars end at 100%.[^44]</p>
</figure>

The force short video exerts on the music market is concentrated in a few songs. In Winkler's data the top 10% made 96% of the videos, so very few songs are the ones videos get made about.

### 2. The Korean case

Korea has devices that link TikTok to music apps directly. According to a November 2024 report, TikTok posts a weekly list of 30 popular tracks as a "TikTok weekly chart" playlist through the TikTok account on Melon's DJ service, and with Melon it introduced a function to save a song found on TikTok into the Melon app. The weekly chart's No. 1 in the fourth week of October was Rosé's "APT.," while Maritang's "The Prettiest Star to You" had been used in more than 2 million short videos and Odetari's "KEEP UP" in more than 1.4 million.[^45] Rosé's agency said "APT." ranked first in Korea and sixth globally in TikTok's "2025 Year in Music."[^46]

Such cases show that the route by which a short-video fad reaches music consumption in Korea has taken firm shape. KOCCA's 11.3% concerns watching the original of video content, and cannot be applied to music directly. For music, Winkler's result is evidence that TikTok exposure supports streaming demand, and the effect is concentrated in viral songs.

### 3. The move into goods

What moves out of short video is not only songs. In the KOCCA survey above, 33.3% of short-form users opened a shopping link in a video and 31.4% of them bought.[^4] Chaining the two rates gives about one purchaser in ten short-form users (about 10.5%) who has bought through a link. That is close to the 11.3% who moved to the original. The two rates have different denominators, so they are used only to gauge size.

## VII. Memes made by AI

> [Question] When AI lowers the cost of making memes, how does the structure above change?

### 1. The word of the year moved from brain rot to slop

Oxford picked "brain rot" in 2024 and Merriam-Webster picked "slop" the next year. Merriam-Webster defined slop as low-quality digital content produced in quantity with AI, citing the absurd videos and junk AI writing of the year, and said the word takes a mocking tone toward AI more than a fearful one.[^6]

### 2. Scale

Kapwing, an online video editing service, studied YouTube Shorts with data from October 2025. A new account's first 500 Shorts held 104 AI-made videos, about 21%, and 33% were classed as "brainrot," compulsive repetition with little meaning. Reviewing the top 100 channels in each country, about 15,000 in all, Kapwing counted 278 AI slop channels with 63 billion views and 221 million subscribers between them, and estimated annual revenue at about 117 million dollars. Spain led in subscribers and South Korea in views (8.45 billion) among the countries named.[^47]

<figure class="chart" id="fig6">
<figcaption><b>Figure 6</b> Makeup of the first 500 Shorts served to a new account (%)</figcaption>
<div class="bars" role="img" aria-label="AI-generated video about 21, brainrot 33">
<div class="br hi"><span class="bl">AI-generated video</span><span class="bt"><i style="width:20.8%" title="104 videos, about 21%"></i></span><b>≈21</b></div>
<div class="br"><span class="bl">Brainrot</span><span class="bt"><i style="width:33%" title="33%"></i></span><b>33</b></div>
</div>
<p class="src">Source: Kapwing analysis (October 2025 data), as reported by the Daily Dot. The report does not say whether the two categories overlap. Bars end at 100%.[^47]</p>
</figure>

The 500-video sample is what a single new account was served, so it cannot be read as the exposure rate of all users. The channel survey gives the scale of channels classed as AI slop within lists of popular channels. That Korean channels rank high on views is a reason to examine how much of this reaches Korean viewers.

### 3. Politics and memes

AI memes are not used for laughs alone. In a 2025 paper on the Romanian elections of 2024 and 2025, Eduard Claudiu Gross and Alicia J.M. Colson analysed how candidates used AI-made memes and crude images on purpose to stage authenticity, push nationalist narratives and slip past the scrutiny of traditional media. They argued that AI slop erodes knowledge infrastructure, changes political communication, and blurs entertainment, misinformation and propaganda.[^48] Memes are a cheap and fast carrier, and researchers have begun to report uses of that carrier in election communication.

### 4. Sora's six months

Sora tried to build a feed made entirely of AI video. OpenAI released the app in late September 2025, and it passed 1 million downloads in under five days. On 24 March 2026 OpenAI posted on X that it was saying goodbye to Sora. The post gave no reason, and CNBC read the move as cost-cutting ahead of a possible listing. Disney's earlier announced investment of 1 billion dollars did not close.[^37] Reports said the early enthusiasm had faded, and no official user figures were published.

Sora tried to set up a new feed from AI video alone and closed within half a year. In the same period AI video was spreading on TikTok and Shorts as one strand of existing feeds. I read this as a sign that in meme circulation a feed where people already gather holds more power than the tool that makes the video. It rests on one case.

### 5. Platform responses

On 19 November 2025 TikTok announced a control within "Manage topics" to see more or less AI-generated content. It cannot be switched off, only turned down or up. TikTok also said it was testing an invisible watermark, applied to videos made with its AI tools and those uploaded with Content Credentials, meant to keep an AI label from being stripped when a video is re-uploaded elsewhere.[^39] TikTok's choice is to give users an option to reduce AI content.

OpenAI's refusal of living artists' styles right after the Ghibli fad is a response of the same kind.[^36] Who may use a style that serves as a meme's raw material has become an open question.

### 6. Chatbots reach 10% for news, and 14% in Korea

AI changes more than the cost of making memes. In interviews with TikTok users, Kang and Lou found that AI helps with creating content and networking.[^32] When the person who makes the video disappears, what gets imitated is a scene a model produced and not a person's gesture. Filming the same template becomes typing the same prompt. The Ghibli-style conversion was like that.

The seeking side has begun to change too. In the Reuters Institute's 2026 report, 10% used AI chatbots for news each week, up from 7% the year before, and 16% of those under 35. Korea, at 14%, was named among the markets where the share had doubled in a year. Only 20% said they trusted chatbot answers, and 62% said they worry about what is real and fake online, up 4 percentage points.[^1] A box for questions is opening as a route that hands people information alongside the feed, and trust in that route is still low.

## VIII. Recent issues

> [Question] Where are the spread of AI-made content and the debate over protecting teens pushing regulation?

### 1. Rules aimed at addictive design

Regulation now reaches the way video arrives.

<p class="tcap" id="tab3"><b>Table 3</b> Rules and ownership changes aimed at the design of short-form circulation, 2025 and 2026</p>

| Place | When | Content | Status |
|---|---|---|---|
| Australia | In force 10 Dec 2025 | Ban on accounts for under-16s, applied to YouTube, TikTok, Snapchat, X and others | About 4.7 million accounts removed within about a month[^40] |
| European Union | 6 Feb 2026 | Preliminary finding that TikTok's infinite scroll, autoplay, push notifications and recommender breach the Digital Services Act | Preliminary, investigation continues[^42] |
| United States | 23 Jan 2026 | TikTok US joint venture, ByteDance stake 19.9%, recommender retrained on US data | Announced as closed[^41] |
| Korea | Jul to Dec 2026 | Minimum sign-up age, age checks, limits on recommendation and infinite scroll under review | Nine bills pending in the National Assembly, none passed[^49][^50] |

<p class="src">Source: notes in each cell.</p>

On 6 February 2026 the Commission preliminarily found that TikTok had not adequately assessed how infinite scroll, autoplay, push notifications and its personalised recommender system affect users' wellbeing, minors and vulnerable adults in particular. It also found that TikTok disregarded signs of compulsive use such as night-time use by minors and how often the app is opened, and that screen-time and parental-control tools are easy to dismiss and add little friction. The Commission said TikTok needs to change the basic design of its service. This is a preliminary finding under the Digital Services Act and not a final decision.[^42] The personalised recommender system is on the list of features at issue.

Australia banned accounts for under-16s from 10 December 2025. About a month after it took effect, the eSafety Commissioner said platforms had removed about 4.7 million accounts held by under-16s and that it was too early to declare full compliance.[^40]

### 2. Who holds the algorithm

In the TikTok US joint venture announced on 23 January 2026, US and global investors hold 80.1% and ByteDance 19.9%. The recommendation algorithm is to be retrained on US user data only and run inside Oracle's cloud.[^41] After retraining, the American app's recommendations will rest on different data. The effect on how memes spread has not been measured. Given audit findings that differences in recommender inputs become differences in exposure, what to watch is an audit of recommendation after retraining with the same methods.

### 3. Korea's debate on youth social media rules

The Korean debate took off in July 2026. At a briefing on 15 July ahead of the presidential work report, the Broadcasting, Media and Communications Commission (hereafter the Media Commission) said it was considering stronger identity and age verification by operators, a mandatory parental-control function, and keeping infinite scroll and autoplay from running without a guardian's consent.[^51] Coverage on 3 August said the ideas included a ban on sign-up under 14 and limits on addictive features such as infinite scroll and recommendation for those under 19, with the government planning a final amendment by year end.[^52]

On 8 November the Media Commission said it was reviewing a bar on sign-up under 14 and mandatory age checks, with an exception where a parent consents. Not providing personalised recommendation and infinite scroll by default on teen accounts was also on the list, but which functions to limit and how far were undecided, and a response was promised by the first half of next year. A schedule that said "within the year" in August became "the first half of next year" in November. Nine bills amending the Information and Communications Network Act were pending in the National Assembly.[^49]

On 2 December five Democratic Party lawmakers, Kim Nam-kuk, Kim Tae-sun, Baek Seung-a, Yoon Gun-young and Lee Yeon-hee, held a press conference at the National Assembly and called for legislation on mandatory age verification, limits on personalised recommendation and late-night notifications, and protective duties and sanctions for large domestic and foreign platforms. The report carried figures that more than half of children who watch Shorts had met harmful content and that 80% of the routes were recommendation, and that in the National Barometer Survey 57% backed an under-14 sign-up limit and 35% opposed. About nine bills had been filed since the first in July 2024 and none had passed. These figures are as the report gave them. The same report said Australia had banned accounts for under-16s, the UK was about to enforce its rule, France was preparing a new bill after a constitutional ruling, and more than 20 countries had passed youth social media laws.[^50]

The debate gathers around two points. The first is scope. In August a Media Commission official said the standard would be services such as YouTube, Instagram, TikTok, Threads and Facebook where accounts or channels interact with an unspecified public. But among the bills in the Assembly is one whose definition of social media is wide enough to include email and messaging, and there is a warning that narrowing the definition could leave YouTube Shorts out.[^52] With Shorts at the centre of Korean short-form use, where the definition draws the line decides the reach of the rule. The second is operators' resistance and trade friction. Infinite scroll, autoplay and personalised recommendation bear directly on time spent and ad revenue, so resistance is expected, and because most platforms are foreign, trade conflict has been raised. The Media Commission explained that the rules apply equally to domestic and foreign operators and that the US and Europe are legislating similarly.[^52]

### 4. Audits as the basis for rules

Regulation needs a way to check how algorithms behave. In a 2026 paper Sara Solarova and colleagues placed accounts posing as minors and adults on TikTok and compared the advertising and recommendations each received. The Digital Services Act bans advertising to minors based on profiling, but its narrow definition of an advertisement leaves out influencer partnerships and brand promotion content, and the paper offers the first empirical evidence of that gap.[^53] In the same year Luka Jure Lars Bekavac and colleagues pointed out that the data very large online platforms provide is limited to certain user groups, aggregate statistics or curated sets, so new methods of auditing at user level are needed.[^54] As audit studies multiply, rules aim at more specific functions, and platforms come under pressure to open their data.

### 5. Copyright and re-editing

Re-edited short-form video collides with the rights of the original's owner. Lee and Kim begin from the point that re-edits use originals without authorisation and can raise legal problems such as copyright infringement.[^33] Variety-show cuts are, as noted, the most watched kind of short-form video in Korea. The sounds of a challenge and the scenes of an edit usually belong to someone. UMG's removal of its music from TikTok is a case of continuing negotiation over rights to the sounds and scenes that serve as raw material for memes.[^44] Chung names unstable revenue, quality control, and copyright and ethical risks as obstacles to the sustainability of Korean short-form content, and proposes governance among many stakeholders, transparent algorithms, a fair revenue-sharing framework and regulatory frameworks.[^17]

## IX. Outlook

> [Question] Judging from the evidence above, what will change and what should be watched?

The issues are still unsettled, so this chapter only points to the directions the evidence suggests. This chapter is my own reading of the evidence above and not a forecast. Each item ends with what to check next.

First, meme lifespans are likely to keep moving toward shorter spans. Studies find that attention is used up faster as content grows,[^14][^15] and AI has sharply cut the cost of making content. Nothing yet in view checks the trend, though Sora shows a case where users did not stay in an AI-only feed. What to check is a direct measurement of the lifespan of challenges and sounds among Korean users.

Second, the default for recommendation in Korea may change. If the proposal not to provide personalised recommendation and infinite scroll by default on teen accounts becomes law, the route by which memes reach that age group may shift from recommendation to search and sharing among acquaintances. A meme grows when many people see the same format at the same time, and with less personalisation, seeing the same video together may become more or less common. The direction is not settled and depends on how the legislation ends. The first checkpoints are the merged review of the nine pending bills and the response the Media Commission will present by the first half of next year.

Third, the move into music is likely to stay concentrated in a few songs. The top 10% of songs made 96% of video creations,[^44] and if that concentration comes from platform design, it holds as long as the design does. The indicator to watch is the same analysis on Korean songs.

Fourth, labelling and user choice will be at issue. TikTok's control for reducing AI content, and European regulators aiming at design, lead toward telling users what they see and why. Once users can adjust their own feeds, the shape of meme spread may divide by user setting. The Commission's final decision and audits of recommendation after the US joint venture's retraining will be the data to check this direction.

## X. Conclusion

> [Question] How does this study answer the question posed at the start?

This study divided the structure by which memes spread and vanish in short-form feeds into six parts. Recommendation responds to user behaviour and still mixes in unfamiliar videos on purpose. Design makes the same sound and format easy to copy, and copies add up to a meme. In Korea cuts of broadcasts and films hold a large share, and the share of viewers who go on to the original is 11.3%. Studies find meme lifespans shortening under competition for limited attention, and the spillover from short video to a song is concentrated in a few songs.

In 2025 and 2026 two things coincided. AI removed the cost of making memes and "slop" became a word of the year, while governments put recommender systems and infinite scroll on the list of regulated design. In Korea the debate stood, in December 2026, at nine bills pending in the National Assembly. A limit of this study is that few studies measure meme lifespans inside TikTok itself.

## References

1. Reuters Institute for the Study of Journalism. *Digital News Report 2026*, executive summary. 16 June 2026. reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary
2. Reuters Institute for the Study of Journalism. *Digital News Report 2025*, executive summary. 2025. reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/dnr-executive-summary
3. Korea Creative Content Agency. Webzine *Content Industry Trend* no. 39, item citing the *2025 Content Usage Survey* (short-form use 58.6%; share continuing to the original 11.3%), in Korean. kocca.kr/n_content/2026/kocca_vol39/sub_3_1.html
4. Asia Economy. Report on the Ministry of Culture, Sports and Tourism and KOCCA *2025 Content Usage Survey* (6,554 respondents aged 10 and over), in Korean. 15 December 2025. view.asiae.co.kr/article/2025121510582925254
5. Oxford University Press. "'Brain rot' named Oxford Word of the Year 2024." 2 December 2024. corp.oup.com/news/brain-rot-named-oxford-word-of-the-year-2024/
6. Merriam-Webster. "2025 Word of the Year: Slop." merriam-webster.com/wordplay/word-of-the-year-2025
7. Shifman, Limor. "Memes in a Digital World: Reconciling with a Conceptual Troublemaker." *Journal of Computer-Mediated Communication* 18(3), 2013, pp. 362–377. doi:10.1111/jcc4.12013
8. Zulli, Diana, and David James Zulli. "Extending the Internet Meme: Conceptualizing Technological Mimesis and Imitation Publics on the TikTok Platform." *New Media & Society* 24(8), 2022, pp. 1872–1890. doi:10.1177/1461444820983603
9. Harper, Paula Clare. "'Use This Sound'." *The Oxford Handbook of Pop Music*. Oxford University Press, 2026, pp. 604–621. doi:10.1093/9780197760284.003.0041
10. Boeker, Maximilian, and Aleksandra Urman. "An Empirical Investigation of Personalization Factors on TikTok." *Proceedings of the ACM Web Conference 2022 (WWW '22)*, 2022, pp. 2298–2309. doi:10.1145/3485447.3512102
11. Vombatkere, Karan, Sepehr Mousavi, Savvas Zannettou, Franziska Roesner, and Krishna P. Gummadi. "TikTok and the Art of Personalization: Investigating Exploration and Exploitation on Social Media Feeds." *Proceedings of the ACM Web Conference 2024 (WWW '24)*, 2024, pp. 3789–3797. doi:10.1145/3589334.3645600
12. Ibrahim, Hazem, et al. "Systematic partisan content skews in TikTok during the 2024 US elections." *Nature* 654(8120), 2026, pp. 1004–1011. doi:10.1038/s41586-026-10447-1
13. Weng, Lilian, Alessandro Flammini, Alessandro Vespignani, and Filippo Menczer. "Competition among memes in a world with limited attention." *Scientific Reports* 2, 335, 2012. doi:10.1038/srep00335
14. Lorenz-Spreen, Philipp, Bjarke Mønsted, Philipp Hövel, and Sune Lehmann. "Accelerating dynamics of collective attention." *Nature Communications* 10, 1759, 2019. doi:10.1038/s41467-019-09311-w
15. Ford, Trenton W., Rachel Krohn, and Tim Weninger. "Competition Dynamics in the Meme Ecosystem." *ACM Transactions on Social Computing* 6(3–4), 2023, pp. 1–19. doi:10.1145/3596213
16. Dawkins, Richard. *The Selfish Gene*. Oxford University Press, 1976.
17. Chung, Jae-Yup. "The Growth of the Korean Short-Form Content Industry, Consumer Behavior, and Future Prospects: An Industrial, Psychological, and Technological Perspective." *The e-Business Studies* 26(3), 2025, pp. 3–23. doi:10.20462/tebs.2025.6.26.3.3
18. Jo, Se-Jin, and Han Hye-Won. "A Study on the Generative Structure of Digital Meme Based on Short-form Platform: Focused on TikTok's Challenge Meme." *Journal of the Korea Contents Association* 24(8), 2024, pp. 130–140. doi:10.5392/jkca.2024.24.08.130
19. TikTok. "How TikTok recommends videos #ForYou." TikTok Newsroom, 18 June 2020. newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you
20. Bhandari, Aparajita, and Sara Bimo. "Why's Everyone on TikTok Now? The Algorithmized Self and the Future of Self-Making on Social Media." *Social Media + Society* 8(1), 2022. doi:10.1177/20563051221086241
21. Consumer Insight, Mobile Telecom Survey wave 41 (first half of 2025, 3,151 respondents aged 14 and over), as reported by ZDNet Korea, in Korean. 17 August 2025. v.daum.net/v/20250817073212400
22. Herald Economy (LA). Report on the Korea Press Foundation and Gallup Korea *2025 Teen Media Use Survey* (2,674 students), in Korean. 7 January 2026. heraldk.com/article/2026010705300002778
23. Pew Research Center. "Teens, Social Media and AI Chatbots 2025." 9 December 2025. pewresearch.org/internet/2025/12/09/teens-social-media-and-ai-chatbots-2025/
24. Tubefilter. Report on Neal Mohan's remarks at Cannes Lions that YouTube Shorts averages 200 billion daily views. 18 June 2025. tubefilter.com/2025/06/18/youtube-shorts-200-billion-daily-views-google-veo-3-ai-neal-mohan/
25. Salles, Julia. "Affect and prediction in short-video social media recommendation algorithm: TikTok and the missing half-second." *New Media & Society* 28(10), pp. 5093–5111. doi:10.1177/14614448251385086
26. Zeng, Jing, and Crystal Abidin. "'#OkBoomer, time to meet the Zoomers': studying the memefication of intergenerational politics on TikTok." *Information, Communication & Society* 24(16), 2021, pp. 2459–2481. doi:10.1080/1369118X.2021.1961007
27. Abidin, Crystal. "Mapping Internet Celebrity on TikTok: Exploring Attention Economies and Visibility Labours." *Cultural Science Journal* 12(1), 2020, pp. 77–103. doi:10.5334/csci.140
28. Turvy, Alex. "Comparing TikTok and Instagram's sociotechnical environments for cultural production." *Platforms & Society* 2, 2025. doi:10.1177/29768624251359796
29. Klug, Daniel, Ella Steen, and Kathryn Yurechko. "How Algorithm Awareness Impacts Algospeak Use on TikTok." *Companion Proceedings of the ACM Web Conference 2023*, 2023, pp. 234–237. doi:10.1145/3543873.3587355
30. Klug, Daniel, Yiluo Qin, Morgan Evans, and Geoff Kaufman. "Trick and Please. A Mixed-Method Study On User Assumptions About the TikTok Algorithm." *13th ACM Web Science Conference 2021*, 2021, pp. 84–92. doi:10.1145/3447535.3462512
31. Taylor, Samuel Hardman, and Yuchi Anthony Chen. "The lonely algorithm problem: the relationship between algorithmic personalization and social connectedness on TikTok." *Journal of Computer-Mediated Communication* 29(5), 2024, zmae017. doi:10.1093/jcmc/zmae017
32. Kang, Hyunjin, and Chen Lou. "AI agency vs. human agency: understanding human–AI interactions on TikTok and their implications for user engagement." *Journal of Computer-Mediated Communication* 27(5), 2022, zmac014. doi:10.1093/jcmc/zmac014
33. Lee, Kangwoo, and Hun Kim. "The Influence of Perception of Re-edited Short-form Video Content on Resistance Intention Toward Original Content: Focusing on Motivation, Substitution and Complementarity, Innovation, and Norms." *Korean Journal of Broadcasting and Telecommunication Studies* 39(1), 2025, pp. 97–139. doi:10.22876/kab.2025.39.1.003
34. Baek, Ji-hye, and Hun Kim. "Does the Use of Re-edited Short-form Drama Content Promote Viewing of Full-length Dramas?" *Journal of Broadcasting and Telecommunications Research* 133, 2026, pp. 89–124. doi:10.22876/kjbtr.2025..133.003
35. Coscia, Michele. "Competition and Success in the Meme Pool: A Case Study on Quickmeme.com." *Proceedings of the International AAAI Conference on Web and Social Media* 7(1), 2013, pp. 100–109. doi:10.1609/icwsm.v7i1.14385
36. Jackson, Fiona. Report on the Ghibli-style image trend and OpenAI's added refusal for living artists' styles. eWeek, 27 March 2025. eweek.com/news/openai-studio-ghibli-ai-art-copyright/
37. CNBC. "OpenAI shutters short-form video app Sora as company reels in costs." 24 March 2026. cnbc.com/2026/03/24/openai-shutters-short-form-video-app-sora-as-company-reels-in-costs.html
38. Dictionary.com. "Word of the Year 2025: 67." 28 October 2025. dictionary.com/e/word-of-the-year-2025/
39. Clover, Juli. "TikTok Adds Toggle to Limit AI Content in For You Feed." MacRumors, 19 November 2025. macrumors.com/2025/11/19/tiktok-ai-content-limits/
40. KSL.com. "Australia social media ban hits 4.7 million teen accounts in first month" (reporting the eSafety Commissioner's statement). 15 January 2026. ksl.com/article/51433618
41. MacRumors. "TikTok Avoids US Ban as Joint Venture Deal Officially Closes." 23 January 2026. macrumors.com/2026/01/23/tiktok-avoids-us-ban-deal-officially-closes/
42. European Commission. "Commission preliminarily finds TikTok's addictive design in breach of the Digital Services Act." 6 February 2026. digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-tiktoks-addictive-design-breach-digital-services-act
43. Ta, Na, Fang Jiao, Cong Lin, and Cuihua Shen. "A computational analysis of the platformization of music: comparing hit songs on TikTok and Spotify." *Information, Communication & Society* 29(3), pp. 1041–1059. doi:10.1080/1369118X.2025.2539297
44. Winkler, Daniel, Christian Hotz-Behofsits, Nils Wlömert, Dominik Papies, and Jūra Liaukonytė. "Does TikTok promote or cannibalize music streaming? Estimands and identification with heavy-tailed outcomes." *Quantitative Marketing and Economics* 24(1), 2026, article 10. doi:10.1007/s11129-026-09312-2
45. Son Bong-seok. "Music discovered on TikTok: heard, enjoyed, shared, forming a chart of its own" (in Korean). Sports Kyunghyang, 12 November 2024. sports.khan.co.kr/article/202411122305003
46. Herald Economy (LA). "Rosé, TikTok '2025 Year in Music': No. 1 in Korea, No. 6 globally" (in Korean). 25 December 2025. heraldk.com/article/2025122502073960696
47. Daily Dot. Report on Kapwing's study of AI slop on YouTube. 7 January 2026. dailydot.com/news/youtube-ai-slop-study/
48. Gross, Eduard Claudiu, and Alicia J.M. Colson. "AI-Slop and Political Propaganda: The Role of AI-Generated Content in Memes and Influence Campaigns." *EON* 6(3), 2025, pp. 289–298. doi:10.56177/eon.6.3.2025.art.1
49. Maeil Shinmun. "Under 14 barred from social media? Infinite scroll and recommendations to be curbed too" (in Korean). 8 November 2026. imaeil.com/page/view/2026110807355756594
50. Asia Economy. "'We cannot leave children alone on social media': five ruling-party lawmakers push a youth social media protection law" (in Korean). 2 December 2026. view.asiae.co.kr/article/2026120216170554799
51. Dailian. "Pay-TV rules to be eased, youth social media and platform rules speed up [Broadcasting, Media and Communications Commission work report]" (in Korean). 16 July 2026. dailian.co.kr/news/view/1667400/
52. YTN. "Ban on social media sign-up under 14? Korea starts regulating teen social media addiction" (in Korean). 3 August 2026. ytn.co.kr/_ln/0545_202608031530012454
53. Solarova, Sara, et al. "The DSA's Blind Spot: Algorithmic Audit of Advertising and Minor Profiling on TikTok." *ACM Conference on Fairness, Accountability, and Transparency (FAccT 2026)*, 2026, pp. 4811–4835. doi:10.1145/3805689.3812355
54. Bekavac, Luka Jure Lars, et al. "Scrutinizing Systemic Risks in Personalized Recommender Systems Through Sock-Puppet Auditing of VLOPs." *ACM Transactions on Recommender Systems* 5(1), 2026, pp. 1–47. doi:10.1145/3795516
