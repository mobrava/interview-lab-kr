# 면접연습실

**한 문제를 내 말로 설명하고, 모범 답변과 비교한 뒤 꼬리 질문까지 이어 가는 한국어 면접 연습입니다.**

[![면접연습실 Mac 공개판 시연 · 질문 선택, 모범 답변, 공부 메모와 꼬리 질문, 문제은행 확인](media/demo.gif)](https://raw.githubusercontent.com/mobrava/interview-lab-kr/main/media/demo.mp4)

[소개 영상 보기 · 28초 · 1080p MP4](https://raw.githubusercontent.com/mobrava/interview-lab-kr/main/media/demo.mp4)　·　[문제 목록](CATALOG.md)　·　[새 문제 제안](https://github.com/mobrava/interview-lab-kr/issues/new?template=question.yml)　·　[꼬리 질문 제안](https://github.com/mobrava/interview-lab-kr/issues/new?template=follow.yml)　·　[👍 추천순](https://github.com/mobrava/interview-lab-kr/issues?q=is%3Aissue%20is%3Aopen%20sort%3Areactions-%2B1-desc)

영상은 공개용 Mac 앱에서 예시 메모로 촬영했습니다. 이 저장소에는 문제은행과 참여·검증 자료를 제공합니다. 앱의 **문제은행 업데이트**에서 서명된 버전을 확인하고 직접 적용할 수 있습니다.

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
