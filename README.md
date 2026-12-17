# 면접연습실

**한 문제를 내 말로 설명하고, 모범 답변과 비교한 뒤 꼬리 질문까지 이어 가는 한국어 면접 연습입니다.**

**Apple Silicon · macOS 14 이상**　|　앱 1.0 · 공개 문제은행 v1 · 315문제

 → **이 Mac에 관하여**에서 칩이 **Apple M…**인지 확인하세요. Intel Mac은 지원하지 않습니다.

> 이 앱은 임시 서명한 빌드로 Apple Developer ID 서명과 공증을 받지 않았습니다. 첫 실행 때 macOS가 개발자나 안전성을 확인할 수 없다며 실행을 차단할 수 있습니다. [Apple의 안전한 실행 안내](https://support.apple.com/ko-kr/102445)

### [↓ Mac용 다운로드 · ZIP](https://github.com/mobrava/interview-lab-kr/releases/latest/download/InterviewLab-Mac.zip)　[릴리스 및 SHA-256](https://github.com/mobrava/interview-lab-kr/releases/latest)

[![면접연습실 Mac 공개판 시연 · 질문 선택, 모범 답변, 공부 메모와 꼬리 질문, 문제은행 확인](media/demo.gif)](https://raw.githubusercontent.com/mobrava/interview-lab-kr/main/media/demo.mp4)

[소개 영상 보기 · 28초 · 1080p MP4](https://raw.githubusercontent.com/mobrava/interview-lab-kr/main/media/demo.mp4)　·　[문제 목록](CATALOG.md)　·　[새 문제 제안](https://github.com/mobrava/interview-lab-kr/issues/new?template=question.yml)　·　[꼬리 질문 제안](https://github.com/mobrava/interview-lab-kr/issues/new?template=follow.yml)　·　[👍 추천순](https://github.com/mobrava/interview-lab-kr/issues?q=is%3Aissue%20is%3Aopen%20sort%3Areactions-%2B1-desc)

영상은 공개용 Mac 앱에서 예시 메모로 촬영했습니다. 공유판 앱은 GitHub Releases에서 받을 수 있습니다.

## 설치와 첫 연습

1. **다운로드** 폴더에서 `InterviewLab-Mac.zip`을 더블클릭합니다. 이미 압축이 풀렸다면 다음 단계로 넘어가세요.
2. **면접연습실 공유판**을 Finder 왼쪽 **응용 프로그램**으로 드래그합니다.
3. **응용 프로그램**에서 앱을 열고 **신입 기본기 → 네트워크**를 선택하세요. TCP와 UDP의 차이를 말한 뒤 **답변했어요**를 누르면 모범 답변과 공부 메모가 열립니다.

<details>
<summary><b>처음 열 때 macOS에서 차단되나요?</b></summary>

공식 릴리스에서 받았고 앱의 출처와 안전성을 신뢰할 때만 진행하세요. 개발자나 공증을 확인할 수 없다는 경고를 닫고 **시스템 설정 → 개인정보 보호 및 보안** 아래에서 **면접연습실 공유판**을 확인한 뒤 **그래도 열기 → 열기**를 선택합니다. 이 앱에만 적용됩니다.

**손상, 악성 소프트웨어, 컴퓨터에 해를 끼칠 수 있다는 경고**가 보이면 열지 말고 중단하세요. [Apple의 Mac 앱 안전하게 열기 안내](https://support.apple.com/ko-kr/102445)

</details>

기본 연습과 메모는 가입이나 추가 설치 없이 오프라인으로 됩니다. 기록은 이 Mac에 저장됩니다. 선택 기능인 Codex 튜터에는 Codex CLI와 별도 계정 연결이 필요합니다.

**새 문제 받기**　오늘 → 문제은행 업데이트 → 문제은행 업데이트 확인 → 변경 내용 확인 후 적용. 앱 자체를 업데이트하려면 연습 설정에서 기록을 백업하고 공유판을 종료한 뒤 같은 이름의 앱을 교체하세요.

## 참여하기

1. GitHub에 로그인하고 직접 쓴 연습 질문을 제안합니다. 꼬리 질문은 [목록](CATALOG.md)에서 앞 질문의 ‘꼬리 제안’을 누르면 ID가 채워집니다.
2. 이미 나온 제안은 이슈 본문의 👍로 추천합니다. 댓글 반응은 집계 대상이 아닙니다.
3. 추천 수는 검토 순서를 정하는 참고 자료입니다. 저장소 소유자가 원문과 출처를 확인하고 최종 질문과 답변을 승인한 뒤 서명한 버전만 앱에 반영됩니다. 제안자 수정, 라벨, 추천만으로는 반영되지 않습니다.

이슈와 작성자 프로필은 공개됩니다. 실제 면접 문항이나 회사별 내부 정보, 기밀, 개인정보, 개인 연락처, 계정·키, 복사한 타인 자료는 올리지 마세요. 제안자가 직접 작성해 이 저장소와 앱에 공개해도 되는 문장만 받습니다.

## 자료와 검증

첫 버전은 신입 기본기 160문제와 응용 155문제입니다. 주제와 기술 문서를 바탕으로 새로 구성한 연습용 문안입니다. 특정 회사의 실제 기출이나 출제 빈도를 뜻하지 않습니다. 사례의 조건과 수치는 연습을 위해 설정했습니다. 경험 설명의 대괄호는 본인 경험에 맞춰 채울 자리입니다. 기술 문서와 사례의 출처는 각 문항의 source에 링크로만 연결합니다. 직접 만든 경험 연습 등은 링크가 없을 수 있습니다.

[최신 버전 정보](manifest.json)에서 version을 확인하고 [bank](bank) 폴더의 해당 번호 JSON을 읽습니다. 첫 파일은 [1.json](bank/1.json)입니다. question과 answer는 말하기 질문과 답변 예시, follow와 followAnswer는 기본 꼬리 문답입니다. 별도 꼬리는 parent가 앞 문항의 ID입니다. ID는 유지됩니다.

Python 3과 cryptography가 있는 로컬 복사본에서 python3 validate.py로 형식·해시·Ed25519 서명을 확인할 수 있습니다. 앱은 별도로 내장한 공개키를 사용합니다. 서명 검증은 공식 발행 여부를 확인하는 절차이며 내용의 정확성을 보증하지 않습니다.

문항별 권리는 각 작성자에게 있습니다. 외부 자료의 권리는 해당 권리자에게 있으며, 별도의 재배포 라이선스를 부여하지 않습니다.
