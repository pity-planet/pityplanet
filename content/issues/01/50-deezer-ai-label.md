---
title_en: Reading Deezer's AI Label
title_ko: "디저가 붙인 'AI 곡' 표시는 무엇을 알려 줄까?"
dek_en: What a tag on a song tells listeners, and what it leaves out.
dek_ko: 디저는 AI가 만든 곡에 표시를 붙여 추천 목록에서 빼 왔고, 2026년 10월에는 검색 결과에서도 숨길 수 있게 하겠다고 밝혔다. 이 표시로 알 수 있는 것과 알 수 없는 것을 디저가 공개한 문서에서 하나씩 가려 본다.
cover_en: 90,000 tracks a day, 1 to 3% of streams
cover_ko: 하루 9만 곡, 재생으로는 1~3%
tag_en: Note
tag_ko: 노트
section: 노트
kind: note
topic: 인터넷문화
category_ko: 인터넷문화
category_en: Internet Culture
category: net
order: 13
author: @yhk
summary_en: Since June 2025 the music service Deezer has tagged albums that contain fully AI-generated tracks and has dropped those tracks from recommendations, and in October 2026 it announced a switch to hide them from search. This note reads Deezer's public documents beside the policies of Spotify, YouTube, Apple Music and Bandcamp and asks what a label settles and what it does not. The label began as the service's own sorting tool against fraudulent streaming and catalogue overload, and only later became information for listeners. A detector's label speaks only for what the detector caught, and the absence of a label means something different on each service. Research suggests the label itself changes how a song is heard. For a label to be useful, services need to say who decided, what the object was, what absence means and who corrects an error.
summary_ko: 디저가 'AI 곡' 표시를 처음 붙인 목적은 가짜 재생과 쏟아지는 업로드를 걸러 내는 데 있었고, 듣는 사람에게 알리는 기능은 나중에 붙었다. 표시는 탐지기가 잡아낸 곡에만 붙으니 표시가 없다고 사람이 만든 곡이라 믿을 수는 없고, 표시가 없을 때 무슨 뜻인지도 서비스마다 다르다.\n누가 판정했는지, 무엇을 대상으로 삼았는지, 표시가 없으면 무슨 뜻인지, 틀렸을 때 누가 고치는지를 서비스가 밝혀야 표시가 쓸모 있어진다. 추천 목록에 뜬 AI 표시를 얼마나 믿어도 되는지 궁금한 독자에게 권한다.
tags: AI 음악 라벨 / AI music label / AI音楽ラベル / étiquette musique IA / 탐지 / detection / 検出 / détection / 스트리밍 / streaming / ストリーミング / streaming / 추천 / recommendation / レコメンド / recommandation / 투명성 / transparency / 透明性 / transparence / 디저 / Deezer / ディーザー / Deezer
date: 2026-10-27
---
=== ko
## 왜 지금 읽는 걸까?

> [질문] 디저가 붙인 표시 하나를 왜 이렇게 길게 읽을까?

<figure class="plate" id="ph1">
<img src="img/50-deezer-app.jpg" data-pt="47,38,26,26" data-print="photo/issue01/print/50-deezer-app_print_gray.jpg" alt="한 손에 든 스마트폰 화면에 디저 앱의 로그인 화면이 떠 있다" loading="lazy">
<figcaption><b>사진 1</b> 스마트폰의 디저 앱 시작 화면. 2016년 1월.</figcaption>
<p class="src">사진: freestocks.org, 2016년 1월 13일. 출처: Flickr, 사진 번호 24309664121. CC0.</p>
</figure>

2026년 10월 13일 디저(Deezer)는 완전히 AI로 만든 곡과 앨범, 그런 곡을 낸 아티스트를 검색 결과에서 숨기는 기능을 연말까지 전 세계에 내놓겠다고 발표했다. 이용자가 켜고 끌 수 있고, 사람이 만들면서 AI를 일부 쓴 곡은 숨기지 않는다.[^1] 같은 발표문을 보면 디저가 2025년 1월부터 2026년 8월까지 탐지해 추천에서 뺀 AI 곡은 4,200만 곡이 넘고, 표시를 붙인 앨범도 1,400만 장이 넘는다. 완전 AI 곡은 하루에 9만 곡 가까이 들어오는데, 많은 날에는 전체 유입의 절반을 넘긴다. 하루치 9만 곡을 곡당 3분으로 잡아 쉬지 않고 들어도 187일, 반년 넘게 걸리는 양이다. 그런데도 이 곡들이 전체 재생에서 차지하는 몫은 1~3%에 머문다.[^1] 수치는 모두 디저가 직접 세어 발표했고 독립된 검증은 거치지 않았다.

굳이 디저 한 곳의 표시를 붙들고 읽는 데는 까닭이 있다. 2025년 가을부터 2026년 가을 사이에 스포티파이, 유튜브 뮤직, 애플뮤직, 밴드캠프가 저마다 AI 곡을 다룰 방침을 내놓았는데, 국내 서비스는 아직 표시를 들이지 않았다.[^2] 다들 'AI 표시'라고 부르지만 무엇에 붙이는지, 누가 판정하는지, 표시가 없으면 무슨 뜻인지가 서비스마다 다르다. 여기서는 디저가 공개한 자료를 기준으로 삼고 다른 서비스의 방침을 나란히 놓아, 표시가 청취자와 음악가에게 실제로 알려 주는 게 무엇인지 따진다. 회사 발표문과 도움말, 논문, 보도를 자료로 썼다.

## 표시가 붙는 방식

> [질문] 디저의 표시는 어떤 절차를 거쳐 붙을까?

디저의 표시는 곡 하나하나를 탐지하는 데서 출발한다. 탐지기는 음악 생성 모델이 곡을 만들면서 남기는 흔적을 찾는데, 디저는 이 흔적을 사람 귀에는 들리지 않아도 소프트웨어는 읽어 내는 패턴이라고 설명한다. 탐지 대상으로 밝힌 생성 서비스는 수노, 유디오, 리퓨전이다.[^3] 판정은 곡마다 내리면서 표시는 앨범에 붙인다. 앨범에서 완전 AI 곡이 탐지되면 그 앨범에 표시가 붙는데, 디저는 그렇다고 모든 곡이 AI라는 뜻은 아니라고 적어 두었다.[^4] 한 곡만 걸린 앨범에서 나머지 곡까지 추천과 검색에서 빠지는지는 디저 문서에 나와 있지 않다.

**표시가 붙은 곡은 알고리즘 추천과 편집 플레이리스트에서 빠진다**. 디저가 부정 재생으로 판단한 재생은 수익 지급에서도 빠진다.[^4] 부정 재생이란 자동 프로그램이나 가짜 계정으로 곡을 되풀이해 틀어서 저작권료를 가로채는 수법을 말한다. 표시는 완전히 AI로 만든 곡에만 붙고, 사람이 만들면서 AI를 일부 쓴 곡은 표시도 받지 않고 검색에서 숨겨지지도 않는다. 디저 최고경영자는 로이터 인터뷰에서 이런 곡은 탐지하기가 더 어렵다고 말했다.[^5]

<aside class="term"><b>부정 재생</b> 사람이 듣지도 않는데 재생 수만 늘리는 행위. 스트리밍 수익은 재생 수에 따라 나뉘기 때문에 가짜 재생이 늘면 다른 음악가가 받을 몫이 준다. 디저는 2025년 6월에 완전 AI 곡 재생의 최대 70%가 부정 재생이라고 했고, 2026년에는 2025년 한 해 동안 완전 AI 곡 재생의 최대 85%가 부정 재생이었다고 밝혔다.[^4][^1]</aside>

표시를 설계한 순서도 따져 볼 만하다. 2025년 6월 표시를 처음 내놓으며 낸 발표문은 청취자에게 알리는 일보다 부정 재생 문제와 추천 제외를 앞에 세웠다. 표시를 붙이고 추천에서 빼고 수익에서 빼는 일이 한 묶음이었고, 청취자가 AI 곡을 직접 피할 수 있는 기능은 2026년 10월에야 따로 예고되었다.[^4][^1] 그러니 표시가 처음 맡은 일은 추천과 정산에서 곡을 걸러 내는 운영이었다. 최고경영자는 첫 발표 때부터 팬에게 알리는 투명성을 내세웠지만, 청취자가 손수 쓸 수 있는 장치는 2026년에 와서야 하나씩 붙었다.

## 탐지기가 잡는 것과 놓치는 것

> [질문] 탐지기는 얼마나 정확하고, 그 수치는 어디까지 믿을 수 있을까?

디저는 탐지기의 정확도가 99.8%이고, 사람이 만든 곡을 AI로 잘못 판정하는 비율은 0.01%에도 못 미친다고 밝힌다. AI 곡을 놓치는 비율은 따로 공개하지 않았다. **정확도 수치를 그대로 넣어 놓치는 비율을 어림하면 1천 곡에 두 곡 안팎이다**.[^3] 사람이 만든 곡을 AI로 잘못 보는 걸 오탐, AI 곡을 놓치는 걸 미탐이라 한다. 이 비율을 하루 유입량에 대 보면 규모가 잡힌다. 완전 AI 곡이 절반을 넘는 날 사람이 만든 곡이 8만 곡, AI 곡이 9만 곡 들어온다고 치면 오탐은 80,000 × (1/10,000) = 8곡이 안 되고, 미탐은 90,000 × 0.002 = 180곡 안팎으로 어림된다. 오탐으로 표시가 붙은 앨범은 추천에서 빠지니 그 음악가는 영문도 모른 채 노출을 잃을 수 있다. 그런데 디저의 공개 문서에는 이의 신청 절차가 적혀 있지 않다.

탐지기의 한계는 디저 연구진이 먼저 짚었다. 2025년 국제 음향·음성·신호처리 학술대회(International Conference on Acoustics, Speech and Signal Processing, ICASSP)에 낸 논문에서, 연구진은 연구용 탐지기가 99.8%의 정확도를 냈다고 쓰고는 곧바로 점수만 보고 안심해서는 안 된다고 경고했다. 음높이를 옮기거나 백색 잡음을 얹거나 MP3 같은 형식으로 다시 저장하면 성능이 크게 떨어졌다. 학습에 쓰지 않은 MusicGen 곡은 99.9% 맞혔지만, 학습한 것과 계열이 다른 오토인코더로 만든 소리를 들려주자 점수가 0 가까이 떨어졌다. 저자들은 모델이 특정 생성 방식의 흔적을 찾다가 흔적이 보이지 않으면 사람의 곡으로 분류하는 쪽으로 기운다고 해석했다. 탐지를 일부러 피하려는 사용자가 나올 테고 새 모델도 계속 나오니 탐지기를 백신처럼 꾸준히 고쳐야 한다고도 썼다. 상용 탐지기는 대부분 소스를 공개하지 않고 논문도 내지 않아 엄밀하게 검증하기 어렵다는 지적도 같은 논문에 있다.[^6]

이 논문의 모델은 연구용이고, 디저가 서비스에 쓰는 탐지기와 같다고 볼 근거는 없다. 디저는 2026년 1월부터 탐지기를 다른 기관에 유료로 빌려주고 있는데, 처음 시험해 본 곳은 프랑스 음악저작권협회 사콤이다.[^3] 그래도 잡아낸 것은 알려 주면서 놓친 것은 알려 주지 못한다는 한계는, 방식이 비슷하다면 서비스용 탐지기에도 비슷하게 나타난다. 디저에서 표시가 없는 곡 가운데에는 탐지기가 놓친 완전 AI 곡도 있고, 애초에 판정 대상이 아닌 혼합 곡도 있다. 표시가 없다고 해서 사람이 만들었다고 보증할 수는 없다.

## 서비스마다 다른 '없음'

> [질문] 표시가 없다는 건 서비스마다 무슨 뜻일까?

서비스마다 방식이 다른 까닭은 곡이 어떻게 만들어졌는지를 누가 아는지 따져 보면 짐작이 간다. **서비스는 완성된 음원 파일을 받을 뿐 제작 과정을 보지 못하고**, 그 과정을 아는 쪽은 아티스트와 음반사, 유통사다. 스포티파이는 자기들이 음악을 만들거나 소유하지 않는다고 밝혔고,[^7] 그래서 이 정보를 유통사가 업계 공통 형식에 담아 올리게 하는 길을 택했다. 애플뮤직도 표시를 같은 공급 경로에 맡겼다. 유튜브는 영상을 올리는 사람에게 직접 묻는다. 디저는 정보가 따라오지 않는 곡이 많다고 보고 음원 자체를 분석했고, 밴드캠프는 신고를 받고 삭제할 권한을 쥔 채 허용 여부를 정했다. 신고에 기대는 쪽은 정보를 모으는 데 돈이 적게 드는 대신 신고가 빠진 곡은 그대로 비어 있다. 탐지는 올라온 곡을 빠짐없이 훑을 수 있어도 탐지기가 아는 범위 밖은 보지 못한다. 같은 '없음'이 서비스마다 다른 뜻을 띠는 것도 여기서 갈린다.

2025년 9월 25일 스포티파이는 음반사와 유통사, 서비스가 곡 정보를 주고받는 공통 형식 DDEX(Digital Data Exchange)에 AI 사용을 공개하는 항목을 넣는 표준을 지원하겠다고 발표했다. 같은 발표에서 음성 복제처럼 허락받지 않은 모방을 금지하고 스팸 필터를 내놓겠다고도 했다.[^7] 2026년 4월 16일부터는 곡 크레딧에 AI 표기를 베타로 띄우기 시작했다. 공개 여부는 아티스트가 음반사나 유통사에 요청해 고르고, 표기는 가사·보컬·연주·제작처럼 역할마다 따로 붙는다. 스포티파이 스스로 밝혔듯 AI 크레딧이 없다고 해서 AI를 쓰지 않았다는 뜻은 아니다.[^8]

<aside class="term"><b>DDEX (Digital Data Exchange)</b> 음반사와 유통사, 스트리밍 서비스가 곡 정보를 주고받을 때 쓰는 업계 공통 형식. 곡 제목과 참여자, 저작권 정보가 이 형식의 파일에 담겨 서비스로 넘어간다. 여기에 AI 사용 항목이 들어가면 유통사가 올린 정보가 곧바로 서비스의 크레딧 화면에 뜰 수 있다.</aside>

애플뮤직은 2026년 3월 업계에 보낸 안내문에서 음반사와 유통사에 작품 이미지·트랙·작곡·뮤직비디오 네 항목의 AI 사용 여부를 표시하게 했다. 처음에는 선택 사항이지만 앞으로 신규 납품부터 필수로 바꿀 예정이라고 했고, 표시를 달지 않은 곡은 AI를 쓰지 않았다고 가정한다고 했다. 3월 보도는 애플이 탐지를 하지 않는다고 전했는데, 애플뮤직 부사장은 4월에 사내 탐지 시스템이 있다고 말했다. 8월에는 AI를 실질적으로 쓴 곡에 태그를 반드시 달게 하고 모든 이용자에게 'Made With AI' 라벨을 보여 주겠다고 업계에 알렸다.[^9] 같은 '없음'이 디저에서는 탐지기가 못 잡았다는 뜻에 가깝고 스포티파이에서는 알 수 없다는 뜻이다. 애플은 아예 없다고 보겠다는 입장이다.

유튜브는 올리는 사람에게 묻는다. 도움말을 보면 AI가 만든 음악이 영상의 중심일 때는 그 사실을 공개해야 하고, 공개하지 않는 일이 거듭되면 영상이 삭제되거나 파트너 프로그램이 정지될 수 있다. 공개했다는 이유만으로 수익이 제한되지는 않는다.[^10] 2026년 10월 14일부터 유튜브 뮤직은 주로 생성형 AI로 만든 곡의 재생 화면에 'AI' 라벨을 띄운다. 라벨을 누르면 곡을 어떻게 만들었는지 알려 주는 창이 열리고, 대상 곡은 음악 파트너의 협조와 자체 탐지 도구로 가려낸다.[^11][^12] 밴드캠프는 2026년 1월 13일 전부 또는 상당 부분을 생성형 AI로 만든 음악을 금지했다. '상당 부분'이 어디까지인지는 공지에 적혀 있지 않고, AI로 의심되는 곡을 삭제할 권리는 서비스에 있다고 했다.[^13]

미국 음반산업협회(Recording Industry Association of America, RIAA)와 그래미 측, 배우·방송인 노동조합(SAG-AFTRA) 등은 2026년 7월 11일 공동 성명을 내고 라벨 두 가지를 제안했다. 리드 보컬이나 핵심 연주를 AI가 만들었거나 프롬프트만으로 만든 곡에는 'AI Generated'를, 리드 보컬과 주된 연주는 사람이 맡고 AI는 표현 요소 일부에만 쓴 곡에는 'AI Assisted'를 붙이자는 안이며, 참여는 자율에 맡긴다.[^14] 스포티파이는 2026년 8월 11일 아티스트에게 붙는 'AI 페르소나' 배지를 발표했다. **배지는 겉으로 내세운 정체성이 AI인지를 알릴 뿐 음악을 어떻게 만들었는지는 따지지 않는다**. 배지가 붙은 프로필은 기본적으로 추천에서 빠진다. 표시를 받은 아티스트에게는 통보가 가고, 아티스트는 스스로 밝히거나 이의를 제기할 수 있다.[^15]

| 서비스 | 표시 대상 | 판정하는 쪽 | 표시가 없을 때 |
|---|---|---|---|
| 디저 | 완전 AI 곡이 든 앨범 | 서비스의 탐지기 | 탐지기가 못 잡았다. |
| 스포티파이 크레딧 | 가사·보컬·연주·제작 등 역할 | 아티스트(유통사 경유) | AI 사용 여부를 알 수 없다. |
| 애플뮤직 | 작품 이미지·트랙·작곡·뮤직비디오 | 음반사·유통사 | AI 사용이 없다고 가정 |
| 유튜브 뮤직 | 생성형 AI로 주로 만든 곡 | 파트너 공개와 자체 탐지 | 공개도 탐지도 없었다. |
| 밴드캠프 | 금지(전부 또는 상당 부분) | 서비스의 판단, 이용자 신고 | 금지 위반으로 신고되지 않았다. |

<p class="src">자료: 각 서비스의 발표문·도움말과 본문 각주의 보도. 마지막 두 줄의 '표시가 없을 때'는 공개 문서의 정책 설명을 바탕으로 정리한 값이다.</p>

**표에 늘어놓고 보면 'AI 표시'라는 같은 말 밑에 서로 다른 주장이 섞여 있다**. 디저의 표시는 곡이 어떻게 만들어졌는지 서비스가 직접 판정한 결과이고, 스포티파이와 애플의 표시는 제작 쪽이 신고한 내용을 그대로 전한다. 유튜브는 두 방식을 섞어 쓰고, 밴드캠프는 아예 허용할지 말지를 정한다. 스포티파이의 페르소나 배지는 곡을 떠나 사람을 두고 하는 주장이다. 같은 곡이 한 서비스에서는 표시를 달고, 다른 서비스에서는 아무 표시 없이 재생될 수 있다.

## 표시가 듣는 사람에게 하는 일

> [질문] 표시는 듣는 사람의 감상을 어떻게 바꿀까?

청취자 대다수는 표시가 있어야 한다고 답했다. 디저가 입소스에 맡겨 2025년 10월 6~10일에 8개국 성인 9,000명을 조사했더니 80%가 완전 AI 음악에는 분명한 표시가 있어야 한다고 답했고, 45%는 그런 음악을 걸러 내고 싶다고, 40%는 만나면 건너뛰겠다고 했다. 같은 조사에서 AI 곡 둘과 사람 곡 하나를 들려주는 맹검 시험을 했는데 97%가 AI로 만든 곡을 가려내지 못했다.[^16] 백분율의 분모는 항목에 따라 전체 응답자이기도 하고 스트리밍 이용자이기도 하다. 그래도 흐름은 읽힌다. 귀로 구별하기 어렵다면 청취자가 기댈 단서는 표시 말고는 별로 없다. 다만 97%는 세 곡을 모두 맞히지 못한 사람의 비율이다. 세 곡을 아무렇게나 찍어도 모두 맞힐 확률이 12.5%인데 정답률이 3%였으니 우연보다도 낮다. 이 결과는 응답이 AI 곡을 사람 곡으로 듣는 쪽으로 쏠렸다는 신호로 읽어야 하고, 사람 귀가 무디다는 증거로 삼기는 어렵다.

뉴스 헤드라인으로 한 실험에서는 AI 표시를 본 독자가 글을 덜 믿었다. 알테이와 길라르디는 미국과 영국에서 4,976명을 모아 두 차례 실험했다. 같은 헤드라인에 AI가 만들었다는 표시를 붙이자, 내용이 참이든 거짓이든, 사람이 썼든 AI가 썼든 독자가 정확하다고 느끼는 정도와 공유하려는 마음이 함께 떨어졌다. 떨어진 폭은 2.66%포인트로, '거짓'이라는 표시를 붙였을 때의 9.33%포인트보다 훨씬 작았다. 연구진은 독자가 AI 표시를 보고 주제를 고르는 일부터 글을 쓰는 일까지 AI가 다 했다고 받아들이기 때문이라고 풀이했다. AI가 가볍게 손만 봤다는 설명을 같이 보여 주자 표시가 붙어 있어도 불신이 생기지 않았다.[^17] 이 연구는 뉴스 헤드라인을 다뤘지만, 표시 하나에 무엇이 담겼는지를 읽는 사람이 스스로 짐작해 채운다는 결과는 음악 표시에도 대 볼 만하다.

음악을 직접 다룬 연구도 나왔다. 스탠퍼드의 사라 우와 리드칼리지의 케빈 홈스는 2026년 3월 논문에서 미국 성인 399명을 대상으로 한 사전 등록* 실험 두 건을 보고했다. 첫 실험(분석 99명)에서는 사람이 작곡한 곡을 MIDI(Musical Instrument Digital Interface, 연주 정보를 기호로 담은 파일 형식, 이하 MIDI)로 연주해 아무 표시 없이 들려주었다. 참가자가 컴퓨터가 만든 곡 같다고 믿을수록 떠올린 이야기가 적었고, 떠올린 이야기에도 덜 빠져들었다.

[*] 실험하기 전에 계획을 미리 공개해 두는 방식으로, 결과를 보고 나서 분석을 바꾸지 못하게 막는다.

둘째 실험(분석 300명)에서는 60초짜리 곡 여덟 편에 '사람 작곡'이나 'AI 작곡'이라는 표시를 붙여 들려주었다. 넷은 사람이 작곡했고, 나머지 넷은 AI 작곡 소프트웨어 AIVA(Artificial Intelligence Virtual Artist)로 만든 대응곡이었다. 'AI'로 표시된 곡을 듣고 이야기를 떠올린 비율은 0.50, '사람'으로 표시된 곡은 0.57이었고, 6점 척도로 잰 이야기의 몰입도는 3.23과 3.42였다. 실제 작곡자와 표시가 어긋나도 방향은 같았다.[^18]

몰입도 차이는 작다. 효과 크기가 편상관 제곱* .01이고, 표시와 실제 작곡자의 상호작용은 유의 수준**에 미치지 못했다. 이야기를 떠올린 비율의 차이는 효과 크기가 .67로 컸다. 곡은 MIDI를 렌더링한 기악곡이었고 참가자는 온라인으로 모았다. 연구진은 'AI' 표시를 본 참가자가 곡에 전하려는 뜻이 담겨 있지 않다고 추론했다고 보았고, 실제 AI 곡에서 효과가 명목상 더 컸으니 소리에 담긴 단서도 한몫했을 수 있다고 덧붙였다. 사람이 쓰고 AI가 일부를 거든 곡에 붙은 표시도 같은 효과를 내는지는 이 연구에서 다루지 않았다.

[*] 편상관 제곱: 표시 하나가 점수가 흔들리는 폭 가운데 얼마를 설명하는지 나타내는 값이다. .01이면 1% 안팎이니 영향이 아주 작다.
[**] 유의 수준: 차이가 우연히 나왔다고 보기 어려운지를 가르는 통계 기준이다.

두 연구만 보면 표시를 본 사람이 곡을 낮춰 들을 수 있다. 몰입도와 신뢰도에 미친 효과가 작았던 것도 사실이고, 헤드라인 실험에서는 정의를 곁들이자 효과가 사라졌으며 팝 음악에서는 반대 결과도 나왔다. 그래도 표시가 맞으면 정보가 되지만, 오탐이거나 무엇을 판정했는지 모르는 채 읽히면 곡이 까닭 없이 깎인다.

## 표시가 알려 주지 않는 것

> [질문] 표시가 알려 주지 못하는 건 무엇일까?

표시는 곡이 좋은지 나쁜지를 말해 주지 않는다. **디저가 판정하는 건 만든 방식이고, 청취자 조사에서 드러난 불편함도 대부분 만든 방식을 겨냥한다**. 돈이 어떻게 흐르는지도 표시로는 알 수 없다. 디저 발표문은 수익 제외 같은 다음 조치는 신중히 검토해야 한다고 적었고,[^1] 최고경영자는 청취자가 직접 골라 들은 완전 AI 곡의 재생에는 수익을 줘야 한다고 본다고 로이터에 말했다.[^5] 정산에서 곧바로 빠지는 건 부정 재생으로 판단된 재생뿐이다. 하지만 추천에서 빠진 곡은 재생이 줄어드니 정산액도 줄고, 디저는 2026년 7월에 여섯 달 넘게 재생되지 않은 AI 곡을 내리겠다고 했다.

음악을 학습 자료로 쓰면서 동의를 받았는지도 표시로는 알 수 없다. 같은 입소스 조사에서 65%는 저작권이 있는 음악을 AI 학습에 쓰면 안 된다고 답했고, 69%는 AI 곡의 수익 배분이 사람의 곡보다 낮아야 한다고 답했다.[^16] 완전 AI라는 표시만 봐서는 그 곡이 누구의 음악을 배워 만들어졌는지, 그 음악가가 동의했는지 알 수 없다.

한국에서는 2026년 1월 22일 시행된 인공지능기본법이 생성형 AI 결과물에 표시를 요구하지만, 음악 서비스 화면에는 아직 표시가 없다. 멜론과 플로, 벅스는 2026년 10월 보도가 나올 때까지 AI 표시를 도입하지 않았고, 업계는 분류 기준이 없고 저작권을 어디까지 인정할지도 불분명하다는 이유를 든다. 한국음악저작권협회에 들어온 생성형 AI 곡 등록 신청은 2025년 한 해 133건이었는데 2026년에는 9월까지만 759건으로 늘었다. 협회는 8월에 AI 곡 가운데 사람이 만든 부분은 신탁 등록을 받아 주기로 했다가 22일 만에 거둬들였다.[^2] 국회가 문제를 제기하고 문화체육관광부가 공론화를 권고한 뒤였다. 어디까지를 AI 곡으로 볼지 정하지 못하면 표시를 붙일 대상도 정할 수 없다. AI가 얼마나 관여한 곡까지 저작물로 등록하고 정산할지가 정해지지 않으면, 표시가 권리와 수익에 어떤 영향을 줄지도 가늠할 수 없다.

유럽연합 AI법은 표시를 법으로 요구한다. 제50조는 음성·이미지·영상·글을 만드는 AI 시스템의 제공자에게, 결과물에 기계가 읽을 수 있는 표시를 남겨 인공적으로 만들어졌다는 걸 탐지할 수 있게 하라고 요구하고, 딥페이크를 만드는 이용자에게는 그 사실을 공개하게 한다. 분명히 예술적이거나 창작적인 작품이라면 공개 의무는 감상을 해치지 않는 적절한 방식으로 그런 콘텐츠가 있다는 사실을 알리는 데서 그친다.[^19] 표시할 책임은 생성 도구를 만든 쪽에 있고 재생 서비스에는 없다. 서비스가 나중에 탐지기로 골라내는 지금의 방식과는 출발점부터 다르다. 생성 단계에서 넣는 워터마크도 완전하지 않다고 앞의 논문은 적었다.[^6]

## 표시를 읽는 법

> [질문] 표시를 읽는 사람은 무엇을 물어야 할까?

이 글의 판단은 이렇다. **완전 AI 곡을 알려 주는 표시는 있어야 하고, 디저가 먼저 내놓은 데에는 값어치가 있다**. 다만 지금의 표시는 청취자가 기대하는 만큼 말해 주지 못한다. 표시는 판정하는 쪽이 자기 능력이 닿는 범위 안에서 내놓는 주장이다. 디저의 표시는 디저의 탐지기가 잡은 것을 말하고, 스포티파이의 크레딧은 유통사를 거쳐 들어온 신고를 옮긴다. 그러니 표시를 읽는 사람은 네 가지를 물어야 한다. 누가 판정했는지, 무엇을 대상으로 삼았는지, 표시가 없으면 무슨 뜻인지, 틀렸을 때 누가 어떻게 바로잡는지.

이 네 가지 가운데 지금 서비스가 공개하는 건 앞의 둘 정도이고 뒤의 둘은 비어 있다. 서비스가 표시 옆에 이 내용을 적어 두고 오탐과 미탐 비율을 독립된 기관에서 검증받으며, 표시를 받은 음악가가 이의를 제기할 경로를 공개한다면 같은 표시라도 훨씬 쓸모 있어진다. 스포티파이가 AI 페르소나 배지에 이의 절차를 붙인 것이 그런 방향의 한 예다. 표시가 그은 선이 음악가의 생계까지 닿으니 정확도와 구제 절차도 청취자 안내만큼 무겁게 다뤄야 한다.

연말에 디저가 검색 숨김 기능을 열면 확인할 게 세 가지다. 검색에서 감춰지는 곡이 표시를 받은 앨범과 범위가 같은지, 한 앨범에서 한 곡이 걸렸을 때 같은 앨범에 실린 사람이 만든 곡도 함께 숨겨지는지, 이의를 제기한 음악가가 어떤 답을 받는지다. 디저 최고경영자는 로이터 인터뷰에서 출시 시점을 12월로 밝혔다.[^5]

## 이 글의 한계

> [질문] 이 글의 비교는 어떤 자료의 범위 안에서 성립할까?

이 글의 비교는 서비스가 공개한 발표문과 도움말, 보도에 기댔고, 앱 화면에 표시가 실제로 어떻게 뜨는지는 다루지 않았다. **회사 수치는 모두 회사가 직접 집계해 발표했을 뿐 독립된 검증을 거치지 않았다**. 디저 탐지기의 정확도 99.8%는 서비스 FAQ에 적힌 값이고, 어떤 방법과 표본으로 평가했는지는 공개되지 않았다. 디저 연구진 논문의 연구용 모델도 똑같이 99.8%를 냈다. 디저 연구진의 논문과 우와·홈스의 실험은 연구용 모델과 MIDI로 렌더링한 기악곡을 썼으니, 서비스 현장의 탐지나 실제 음원 감상에 그대로 넓혀 적용하기는 어렵다. 'AI 곡'의 정의가 서비스마다 달라서 표의 비교는 대략적이고, 한국 서비스의 현황은 2026년 10월 보도 한 건에 기댔다.

## 참고문헌

1. Deezer. AI 음악 필터(토글) 발표문, 2026.10.13., 통계 기준 2026. 8. https://newsroom-deezer.com/2026/10/deezer-ai-music-toggle/. 접속일 2026.12.12.
2. 김지원. 「유튜브는 'AI 음악' 표시하는데…손놓은 韓 플랫폼」. 서울경제, 2026.10.22. https://www.sedaily.com/article/20105050. 접속일 2026.12.12.
3. Deezer. 「Deezer deploys cutting-edge AI detection tool for music streaming」, 2025.1.24., 2026년 갱신된 FAQ 포함. https://newsroom-deezer.com/2025/01/deezer-deploys-cutting-edge-ai-detection-tool-for-music-streaming/. 접속일 2026.12.12.
4. Deezer. 「Deezer launches world's first AI tagging system for music streaming」, 2025.6.20., 2026. 7. 기준 갱신된 FAQ 포함. https://newsroom-deezer.com/2025/06/deezer-launches-worlds-first-ai-tagging-system-for-music-streaming/. 접속일 2026.12.12.
5. Deezer 최고경영자 로이터 인터뷰(2026.11.17.). TechTimes UK 보도 인용. https://www.techtimes.co.uk/deezer-filter-hide-ai-generated-music-december-2026-1810084. 접속일 2026.12.12.
6. Afchar, Darius, Gabriel Meseguer-Brocal, and Romain Hennequin. 「AI-Generated Music Detection and its Challenges」. *ICASSP 2025*. arXiv:2501.10111. https://arxiv.org/abs/2501.10111. 접속일 2026.12.12.
7. Spotify. 「Spotify Strengthens AI Protections for Artists, Songwriters, and Producers」, Spotify Newsroom, 2025.9.25. https://newsroom.spotify.com/2025-09-25/spotify-strengthens-ai-protections/. 접속일 2026.12.12.
8. Dalugdug, Mandy. 「Spotify to show AI tags in Song Credits, where artists have chosen to disclose through their label or distributor」. *Music Business Worldwide*, 2026.4.23. https://www.musicbusinessworldwide.com/spotify-to-show-ai-tags-in-song-credits-where-artists-have-chosen-to-disclose-through-their-label-or-distributor/. 접속일 2026.12.12.
9. 「Apple Music Rolling Out Disclosure Tags for AI-Made Songs」. *MacRumors*, 2026.3.5. (Apple의 업계 안내문 보도) https://www.macrumors.com/2026/03/05/apple-music-ai-transparency-tags/ ; Clover, Juli. 「Apple Music to Label AI-Generated Songs」. *MacRumors*, 2026.8.20. (Apple의 업계 이메일 보도, 4월 빌보드 인터뷰의 부사장 발언 인용) https://macrumors.com/2026/08/20/apple-music-to-label-ai-generated-songs. 접속일 2026.12.12.(첫째), 2026.12.13.(둘째)
10. YouTube 고객센터. 변경·합성 콘텐츠 공개 안내(AI 사용 표시). https://support.google.com/youtube/answer/14328491. 접속일 2026.12.12.
11. YouTube. 「YouTube Music AI labels」, YouTube 공식 블로그, 2026.10.14. https://blog.youtube/news-and-events/youtube-music-ai-labels/. 접속일 2026.12.12.
12. 「YouTube Music AI label」. *9to5Google*, 2026.10.14. https://9to5google.com/2026/10/14/youtube-music-ai-label/. 접속일 2026.12.12.
13. Bandcamp. 「Keeping Bandcamp Human」, Bandcamp 블로그, 2026.1.13. https://blog.bandcamp.com/2026/01/13/keeping-bandcamp-human/. 접속일 2026.12.12.
14. 미국 음반산업협회(RIAA), 그래미 측, SAG-AFTRA, Human Artistry Campaign 등 공동 성명(AI 음악 표시 체계), 2026.7.11. i95rock.com 전재 기사 「Music Industry Announces Labeling System to Alert Fans of AI Use in Songs」 인용. https://i95rock.com/ixp/295/p/music-industry-announces-labeling-system-to-alert-fans-of-ai-use-in-songs/. 접속일 2026.12.12.
15. 「Spotify to slap 'AI Persona' badges on AI-generated artist profiles」. 로이터 보도, *The Star*(말레이시아), 2026.8.12. https://www.thestar.com.my/tech/tech-news/2026/08/12/spotify-to-slap-039ai-persona039-badges-on-ai-generated-artist-profiles-. 접속일 2026.12.12.
16. Deezer·Ipsos. AI 음악 인식 조사 발표문, 2025. 11. (조사 2025.10.6~10., 8개국 성인 9,000명). https://newsroom-deezer.com/2025/11/deezer-ipsos-survey-ai-music/. 접속일 2026.12.12.
17. Altay, Sacha, and Fabrizio Gilardi. 「People are skeptical of headlines labeled as AI-generated, even if true or human-made, because they assume full AI automation」. *PNAS Nexus* 3(10), 2024, pgae403. https://doi.org/10.1093/pnasnexus/pgae403. 접속일 2026.12.12.
18. Wu, Sarah H., and Kevin J. Holmes. 「Is there a 'mind' behind the music? Attributing music to AI can suppress narrative meaning-making」. *Cognitive Research: Principles and Implications* 11, 2026, article 19. https://doi.org/10.1186/s41235-026-00715-z. 접속일 2026.12.12.
19. Regulation (EU) 2024/1689 (AI Act), Article 50. https://artificialintelligenceact.eu/article/50/. 접속일 2026.12.12.

=== en
## Why read it now

> [Question] Why read a single Deezer label at length?

<figure class="plate" id="ph1">
<img src="img/50-deezer-app.jpg" data-pt="47,38,26,26" data-print="photo/issue01/print/50-deezer-app_print_gray.jpg" alt="A hand holding a smartphone that shows the Deezer app log-in screen" loading="lazy">
<figcaption><b>Photo 1</b> The start screen of the Deezer app on a smartphone, January 2016.</figcaption>
<p class="src">Photo: freestocks.org, 13 January 2016. Source: Flickr photo 24309664121. CC0.</p>
</figure>

On October 13, 2026, Deezer announced a switch, due worldwide before the end of the year, that hides fully AI-generated tracks, albums and the artists behind them from search results. Listeners can turn it on and off, and tracks made by people with some help from AI fall outside it.[^1] According to the same release, Deezer detected and removed more than 42 million AI tracks from recommendations between January 2025 and August 2026, and tagged more than 14 million albums. It receives close to 90,000 fully AI-generated tracks a day, more than half of all deliveries on peak days. Those tracks make up only 1 to 3% of total streams.[^1] All of these figures were counted and published by Deezer itself, and none has been independently checked.

There is a separate reason to read one service's feature at length. Between the autumn of 2025 and the autumn of 2026, Spotify, YouTube Music, Apple Music and Bandcamp each set out a policy for AI tracks, and Korean services have not yet introduced a label.[^2] Everyone calls it an "AI label," but what gets labeled, who decides, and what the absence of a label means differ from service to service. This note takes Deezer's public documents as the reference point, sets the others beside them, and asks what a label settles for listeners and for musicians, and what it leaves open. The sources are company announcements and help pages, papers and press reports.

## How the label gets attached

> [Question] By what procedure is the Deezer label attached?

Deezer's label starts with detection at the level of the single track. The detector looks for traces that music generation models leave in the process of making a song. Deezer describes them as patterns that people cannot hear but software can read. The generators it names are Suno, Udio and Riffusion.[^3] Detection is decided track by track, but the label goes on the album. If a fully AI-generated track is detected on an album, the album is tagged, and Deezer wrote that this does not mean every track is AI.[^4] How an album with only one flagged track is handled is not spelled out in Deezer's documents.

A tagged track is dropped from algorithmic recommendations and editorial playlists. Streams that Deezer judges fraudulent are also excluded from payment.[^4] Fraudulent streaming means automated programs or fake accounts playing a track over and over to collect royalties. The label covers only fully AI-generated tracks. A track in which a person used AI for some part is neither labeled nor hidden in search, and in a Reuters interview Deezer's chief executive said such tracks are harder to detect.[^5]

<aside class="term"><b>Fraudulent streaming</b> Plays that inflate a count without anyone listening. Streaming income is divided according to play counts, so fake plays take from other musicians' shares. Deezer said in June 2025 that up to 70% of the streams on fully AI tracks were fraudulent, and in 2026 that up to 85% of such streams in 2025 were.[^4][^1]</aside>

The order of the design is worth noticing. The June 2025 release that introduced the label put the fraud problem and exclusion from recommendations ahead of any notice to listeners. The label, the removal from recommendations and the cut in payment were one package, and a feature that lets listeners avoid AI tracks themselves was announced separately only in October 2026.[^4][^1] The label seems to have been built first as a way for the service to tidy its catalogue, with its character as information for listeners added later.

## What the detector catches and what it misses

> [Question] How accurate is the detector, and how far can the figure be trusted?

Deezer states that the detector catches 99.8% of AI tracks and wrongly flags fewer than one human-made track in 10,000. It misses about two AI tracks in 1,000.[^3] Wrongly flagging a human track is called a false positive, and missing an AI track a false negative. Applying the rates to a day's intake gives a sense of scale. On a day when AI tracks are more than half of the intake, with 80,000 human-made tracks and 90,000 AI tracks arriving, false positives come to 80,000 × (1/10,000) = 8 at most and false negatives to 90,000 × 0.002 = 180. An album flagged by mistake falls out of recommendations, so its musician can lose exposure without knowing why. Deezer's public documents spell out no appeals procedure.

Deezer's own researchers wrote about the limits first. In a paper at the 2025 ICASSP signal-processing conference, they reported that a research detector reached 99.8% accuracy and warned in the same breath that a score is not enough. In their experiments performance dropped sharply when pitch was shifted, noise was added or the audio was re-saved in a compressed format, and it did not carry over to tracks from generators it had not been trained on. The authors read this as a model that looks for the traces of a particular generation method and falls back on "real" when it finds none. They wrote that some users will try to evade detection and that new models keep appearing, so a detector has to be patched continually, like antivirus software. They also noted that most commercial detectors are closed-source and unpublished, which makes rigorous checking difficult.[^6]

The model in that paper is a research model, and nothing shows it is the same as the detector Deezer runs in production. Deezer says its detector has been licensed to organizations since January 2026, that the French music rights society Sacem has tested it and that Billboard uses it to check its charts.[^3] Still, a limit that tells you what a detector caught but not what it missed tends to remain wherever the method is similar. On Deezer, a track without a label is one the detector did not flag, which is no guarantee that a person made it.

## The same "nothing" means different things

> [Question] What does the absence of a label mean on each service?

The differences between services can be traced to who holds the information about how a track was made. A service receives a finished audio file and does not see the process, which is known to the artist, the label and the distributor. Spotify has said that it does not create or own music,[^7] and it chose to have distributors pass this information along in the industry's common format. Apple Music likewise left the labeling to the same supply route. YouTube asks the uploader directly, Deezer analyzes the audio itself on the premise that many tracks arrive without such information, and Bandcamp settled what is allowed through reports and the right to remove. Methods that rely on reports are cheap to gather but empty wherever a report is missing, and methods that rely on detection can sweep every upload but are limited to what the detector knows. The paragraphs below show how this difference turns the same "nothing" into different meanings.

Spotify went another way. On September 25, 2025, it said it would support a standard in DDEX, the common format in which labels, distributors and services exchange track information, for disclosing AI use. The same announcement banned unauthorized voice imitation and promised a spam filter.[^7] On April 16, 2026, it began showing AI notes in song credits as a beta. The artist chooses to disclose by asking a label or distributor, and the notes attach to roles such as lyrics, vocals, instruments and production. As Spotify itself says, the absence of an AI credit does not mean AI was not used.[^8]

<aside class="term"><b>DDEX (Digital Data Exchange)</b> A common format that the music industry uses when labels, distributors and streaming services exchange track information. Titles, contributors and rights data reach the service as files in this format. If an AI-use field is part of it, what a distributor uploads can appear straight away on the service's credits screen.</aside>

In a March 2026 notice to the industry, Apple Music had labels and distributors mark AI use in four fields: artwork, track, composition and music video. The tags are optional now and meant to become required for new deliveries, and if no tag is given, no AI use is assumed. Reports say Apple does no detection and that no procedure for cross-checking the tags is visible.[^9] The same "nothing" means roughly "not caught" on Deezer and "unknown" on Spotify. Apple takes it to mean none.

YouTube asks the uploader. Its help page says AI-made music that is the focus of a video must be disclosed, that repeated failure to disclose can lead to removal or suspension from the Partner Program, and that disclosure alone does not limit monetization.[^10] On October 14, 2026, YouTube Music began showing an "AI" label on the playback screen for songs made primarily with generative AI. Tapping it opens a panel on how the song was made, and YouTube identifies songs with help from music partners and its own detection tools.[^11][^12] On January 13, 2026, Bandcamp banned music made wholly or in substantial part with generative AI. The announcement does not say what "substantial" means, and the service reserves the right to remove anything it suspects.[^13]

In a joint statement of July 11, 2026, the Recording Industry Association of America, the Recording Academy, SAG-AFTRA and others proposed two labels: "AI Generated" for songs whose lead vocal or key instrumental performance was made by AI, or which came from prompts alone, and "AI Assisted" for songs whose lead vocal and main instrumentation were performed by people with AI used for some expressive elements. Participation is voluntary.[^14] On August 11, 2026, Spotify announced an "AI Persona" badge that attaches to artists. What the badge reports is whether a public identity is AI; it does not look at how the music was made. Badged profiles are left out of recommendations by default, and a flagged artist is notified and can disclose or appeal.[^15]

| Service | What is labeled | Who decides | When there is no label |
|---|---|---|---|
| Deezer | Albums with fully AI tracks | The service's detector | The detector did not catch it |
| Spotify credits | Roles such as lyrics, vocals, instruments, production | The artist, via a distributor | Unknown whether AI was used |
| Apple Music | Artwork, track, composition, music video | Labels and distributors | No AI use is assumed |
| YouTube Music | Songs made primarily with generative AI | Partner disclosure and own detection | Neither disclosed nor detected |
| Bandcamp | Banned (wholly or in substantial part) | The service's judgment, user reports | Not reported as a violation |

<p class="src">Source: each service's announcements and help pages, and the reports cited in the notes. The last two rows of "When there is no label" are drawn from the services' public policy descriptions.</p>

In the table, different claims sit under the one phrase "AI label." Deezer reports the service's own judgment of how a track was made, while Spotify and Apple pass on what the production side reports. YouTube mixes the two, and Bandcamp settles what is allowed at all. The Spotify persona is a claim that leaves the track and points at a person. The same song can carry a label on one service and play with no mark on another.

## What a label does to the listener

> [Question] What does a label do to the way a listener hears?

Listeners say loudly that they want labels. In a survey that Deezer commissioned from Ipsos, run October 6 to 10, 2025, among 9,000 adults in eight countries, 80% said fully AI music should be clearly labeled, 45% wanted to filter it out and 40% said they would skip it. In a blind test with two AI songs and one human song, 97% could not pick out an AI-made one.[^16] Deezer commissioned the survey, and the base for the percentages is all respondents or streaming users depending on the item. The direction is still plain. If the ear cannot tell, the label is the only cue a listener has.

But a label changes how one listens the moment it is read. Altay and Gilardi ran two experiments with 4,976 people in the United States and the United Kingdom. When the same headline carried an AI-generated label, people rated it as less accurate and were less willing to share it, whether it was true or false and whether a person or an AI wrote it. The drop was 2.66 percentage points, much smaller than the 9.33 points for a "false" label. The authors explained that readers take the label to mean that AI chose the topic and wrote everything, and when a definition said AI had only lightly edited, the label stopped producing distrust.[^17] That study dealt with news headlines. Still, its finding that readers fill in for themselves what a label contains is worth holding up against music labels.

Music has now been studied directly. In a March 2026 paper, Sarah Wu of Stanford and Kevin Holmes of Reed College reported two preregistered* experiments with 399 US adults. In the first (99 analyzed), people heard unlabeled MIDI performances of human-composed pieces, and the more strongly they believed a piece was computer-made, the fewer stories they imagined and the less engaging those stories were.

[*] Preregistered: the plan and the method of analysis are published before the experiment is run, which prevents the analysis from being changed after the results are seen.

In the second (300 analyzed), people heard eight 60-second pieces, each labeled "Human" or "AI" as the composer. Four pieces were human-composed and four were counterparts made with the AI composition software AIVA. For pieces labeled "AI," the share of listeners imagining a story was 0.50, against 0.57 for pieces labeled "Human," and the engagement of the story was 3.23 against 3.42 on a six-point scale. The direction held whichever composer was actually behind the piece.[^18]

The differences are small. The effect size for engagement was a partial eta squared* of .01, and the interaction between label and actual composer fell short of significance**. The pieces were rendered from MIDI, all instrumental, and the participants were recruited online. The authors read the label as prompting an inference that the music has no intended message, and since the effect was nominally larger for the real AI pieces, they allowed that acoustic cues also played a part. Whether a label on a human track with some AI help has the same effect was not studied there.

[*] Partial eta squared: the share of the variation in scores that one factor accounts for. A value of .01 is about 1%, a very small effect.
[**] Significance: the statistical standard for judging whether a difference is unlikely to have arisen by chance.

Taken together, the two studies say that where tracks are hard to tell apart, the label becomes nearly the only cue for the listener, and that cue tends to work by lowering the value of the track. When the label is right it carries information; when it is a false positive, or is read without knowing what it covers, the track is marked down for no reason.

## What a label does not settle

> [Question] What does a label leave untold?

A label does not settle whether a track is good. What Deezer judges is how it was made, and most of the discomfort in the listener survey points at how it was made. The flow of money is the same. Deezer's release says further steps such as demonetization need careful consideration,[^1] and its chief executive told Reuters he believes streams of fully AI tracks that listeners choose to play should earn royalties.[^5] What is cut from payment today is only the streams judged fraudulent, not every labeled track.

Whether musicians consented to the use of their music as training material cannot be told from a label either. In the same Ipsos survey 65% said copyrighted music should not be used to train AI, and 69% said payouts for AI tracks should be lower than for human ones.[^16] "Fully AI" does not say whose music the system learned from or whether those musicians agreed.

In Korea the questions around labels are still at an earlier stage. According to an October 2026 report, Melon, Flo and Bugs have not introduced AI labels, and the industry gives unclear classification criteria and an unclear scope of copyright recognition as reasons. Applications to the Korea Music Copyright Association to register generative-AI songs rose from 133 in 2025 to 759 through September 2026. In August the association allowed trust registration of the human-made parts of AI works and withdrew the policy after 22 days.[^2] Until it is settled how far a song counts as AI, there is nothing fixed to attach a label to, and until it is settled how much AI involvement a work can have and still be registered and paid, nobody can say what a label would do to rights and income. The reversal of the registration policy after 22 days reads as coming from the same missing standard.

The EU AI Act makes labeling a legal requirement. Article 50 requires providers of AI systems that generate audio, images, video or text to mark outputs in a machine-readable way so that they can be detected as artificially generated, and requires those who make deepfakes to disclose it. For an evidently artistic or creative work, the duty is limited to disclosing the existence of such content in a manner that does not hamper enjoyment of the work.[^19] The responsibility for marking lies with the makers of generation tools and not with the playback service. That differs from the present practice of services catching tracks afterward with a detector, and the paper discussed above wrote that watermarks inserted at generation are not flawless either.[^6]

## How to read a label

> [Question] What should a person reading a label ask?

This note's judgment is as follows. A label that tells listeners about fully AI tracks is needed, and what Deezer put out first has value. But today's labels do not say as much as listeners expect. A label is a claim a judge makes within the limits of its ability. Deezer's label is about what Deezer's detector caught, and Spotify's credit passes on a report that came through a distributor. So whoever reads a label should ask four things: who decided, what was the object, what does the absence mean, and who corrects it, and how, when it is wrong.

Of the four, services today disclose perhaps the first two, and the last two are empty. The same label would become far more useful if services wrote these things beside it, had an independent body verify false-positive and false-negative rates, and published a route by which a labeled musician can object. Spotify attaching an appeal procedure to the persona badge is one example of that direction. Because the line a label draws reaches musicians' livelihoods, accuracy and remedies deserve the same weight as the notice to listeners.

When Deezer's switch opens at year's end there are things to watch: whether the range of tracks hidden from search is the same as the range of tagged albums, whether a human-made track on the same album is hidden when one track is flagged, and what answer an objecting musician receives. Deezer's chief executive gave December as the launch timing in a Reuters interview.[^5]

## Limits

The comparison rests on what services have published in announcements, help pages and press reports, and does not cover how labels actually appear in each app. Every company figure was counted and published by the company without independent verification, and the 99.8% accuracy of Deezer's detector is a value from a service FAQ whose evaluation method and sample are not public. The Deezer researchers' paper and the Wu and Holmes experiments rest on research models and MIDI-rendered instrumental clips, so generalizing them to detection in production and to listening to released recordings has limits. The definition of an "AI track" differs by service, so the table is a rough comparison, and the Korean picture rests on a single October 2026 report.

## References

1. Deezer. Announcement of the AI music filter toggle, Oct. 13, 2026, with statistics as of Aug. 2026. newsroom-deezer.com/2026/10/deezer-ai-music-toggle/
2. Kim Ji-won. "YouTube labels AI music, while Korean platforms stand by" (in Korean). Seoul Economic Daily, Oct. 22, 2026. sedaily.com/article/20105050
3. Deezer. "Deezer deploys cutting-edge AI detection tool for music streaming," Jan. 24, 2025, including the FAQ as updated in 2026. newsroom-deezer.com/2025/01/deezer-deploys-cutting-edge-ai-detection-tool-for-music-streaming/
4. Deezer. "Deezer launches world's first AI tagging system for music streaming," June 20, 2025, including the FAQ as updated in July 2026. newsroom-deezer.com/2025/06/deezer-launches-worlds-first-ai-tagging-system-for-music-streaming/
5. Interview with Deezer chief executive Alexis Lanternier, Reuters, Nov. 17, 2026, as reported by TechTimes UK. techtimes.co.uk/deezer-filter-hide-ai-generated-music-december-2026-1810084
6. Afchar, Darius, Gabriel Meseguer-Brocal, and Romain Hennequin. "AI-Generated Music Detection and its Challenges." *ICASSP 2025*. arXiv:2501.10111.
7. Spotify. "Spotify Strengthens AI Protections for Artists, Songwriters, and Producers." Spotify Newsroom, Sept. 25, 2025. newsroom.spotify.com/2025-09-25/spotify-strengthens-ai-protections/
8. Dalugdug, Mandy. "Spotify to show AI tags in Song Credits, where artists have chosen to disclose through their label or distributor." *Music Business Worldwide*, Apr. 23, 2026.
9. "Apple Music Rolling Out Disclosure Tags for AI-Made Songs." *MacRumors*, Mar. 5, 2026 (reporting Apple's notice to the industry).
10. YouTube Help. Disclosing altered or synthetic content (AI use). support.google.com/youtube/answer/14328491
11. YouTube. "YouTube Music AI labels." YouTube Official Blog, Oct. 14, 2026. blog.youtube/news-and-events/youtube-music-ai-labels/
12. "YouTube Music AI label." *9to5Google*, Oct. 14, 2026. 9to5google.com/2026/10/14/youtube-music-ai-label/
13. Bandcamp. "Keeping Bandcamp Human." Bandcamp blog, Jan. 13, 2026. blog.bandcamp.com/2026/01/13/keeping-bandcamp-human/
14. Joint statement of the Recording Industry Association of America, the Recording Academy, SAG-AFTRA, the Human Artistry Campaign and others on an AI music labeling system, July 11, 2026, as republished by i95rock.com, "Music Industry Announces Labeling System to Alert Fans of AI Use in Songs."
15. "Spotify to slap 'AI Persona' badges on AI-generated artist profiles." Reuters, as published by *The Star* (Malaysia), Aug. 12, 2026.
16. Deezer and Ipsos. Survey release on perceptions of AI music, Nov. 2025 (fielded Oct. 6–10, 2025; 9,000 adults in eight countries). newsroom-deezer.com/2025/11/deezer-ipsos-survey-ai-music/
17. Altay, Sacha, and Fabrizio Gilardi. "People are skeptical of headlines labeled as AI-generated, even if true or human-made, because they assume full AI automation." *PNAS Nexus* 3(10), 2024, pgae403. doi:10.1093/pnasnexus/pgae403
18. Wu, Sarah H., and Kevin J. Holmes. "Is there a 'mind' behind the music? Attributing music to AI can suppress narrative meaning-making." *Cognitive Research: Principles and Implications* 11, 2026, article 19. doi:10.1186/s41235-026-00715-z
19. Regulation (EU) 2024/1689 (AI Act), Article 50. artificialintelligenceact.eu/article/50/
