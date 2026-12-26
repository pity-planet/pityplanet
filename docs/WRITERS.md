# 외부 필진 계정 안내 (운영진용)

필진은 독자와 별개로 GitHub 계정과 접근 토큰으로 /admin/에 들어와 글을 올립니다. 사이트 독자 화면에는 관리 기능이 보이지 않고, 주소(webwobble.kr/admin/)를 알고 토큰이 있는 사람만 들어올 수 있습니다.

## 고문이 하는 일 (필진 한 명당 1분)

1. github.com에 pity-planet 계정으로 로그인합니다.
2. 저장소 pity-planet/pityplanet을 열고 Settings, Collaborators, Add people을 차례로 누릅니다.
3. 필진의 GitHub 아이디를 입력하고 초대합니다. 권한은 Write로 둡니다.
4. 필진에게 "메일로 간 초대를 수락하고, 아래 필진 쪽 순서를 따라 달라"고 전합니다.
5. 글에 찍힐 필자 이름을 정하려면 저장소의 content/authors.json에 한 줄을 더합니다. 예: "hong-gildong": "홍길동". 줄이 없으면 필자 이름은 @아이디로 들어갑니다. (이 파일을 고쳐 주는 일은 제가 대신할 수 있습니다.)

## 필진이 하는 일

1. 초대 메일을 열어 수락합니다.
2. github.com, 오른쪽 위 프로필, Settings, 맨 아래 Developer settings, Personal access tokens, Tokens (classic), Generate new token (classic)을 차례로 누릅니다.
3. Note에 webwobble라고 쓰고 Expiration은 90일로 둡니다. 체크 칸은 repo를 켭니다. 원고 저장소가 비공개라 public_repo만으로는 로그인되지 않습니다.
4. Generate token을 누르면 ghp_로 시작하는 글자가 나옵니다. 이 화면을 나가면 다시 볼 수 없으니 바로 복사합니다.
5. webwobble.kr/admin/ 에서 그 글자를 붙여 넣고 로그인합니다. 한 번 하면 그 기기에 저장됩니다.
6. 새 글을 누르면 필자 칸에 본인 이름이 이미 들어 있습니다. 쓰고 저장하면 1~2분 뒤 사이트에 나타납니다.

## 알아 둘 점

- 필진 권한은 고문과 같습니다. 모든 글을 고치고 지울 수 있으므로 믿는 사람에게만 초대하세요. 잘못 지워도 GitHub 기록에서 되살릴 수 있습니다.
- 토큰은 비밀번호와 같습니다. 남에게 보내지 말고, 유출했다면 Settings의 같은 화면에서 지우면 즉시 막힙니다.
- 협업자의 토큰은 다른 사람 저장소에는 세밀한 권한(fine-grained)을 줄 수 없어서 classic 방식입니다. repo를 켠 토큰은 그 필진 계정이 들어갈 수 있는 저장소 전체에 통하므로 만료일을 짧게 두고 남에게 보이지 않게 합니다.
- 활동을 끝낸 필진은 저장소 Settings, Collaborators에서 빼면 그 순간부터 저장이 막힙니다.
- 더 안전하게 가려면 저장소를 GitHub 조직 계정으로 옮기고 조직 구성원으로 초대하는 방법이 있습니다. 필요하면 말씀해 주세요.
