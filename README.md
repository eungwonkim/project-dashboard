# project-dashboard — Claude Code 스킬

프로젝트 데이터(CSV·엑셀·JSON 등)를 주고 말로 요청하면, **회사 표준 디자인의 현황판(대시보드)** 을 만드는 Claude Code 스킬입니다.
화면의 디자인과 구성 틀은 늘 같고, 내용(지표·분류·카드)은 프로젝트 데이터에 맞춰 달라집니다.

- GitHub: https://github.com/eungwonkim/project-dashboard
- 내려받기(zip): https://kewportal.duckdns.org/public/nds-sales-dashboard-report#nrp-10

## 설치

**git으로 받기**

```bash
git clone https://github.com/eungwonkim/project-dashboard.git ~/.claude/skills/project-dashboard
```

최신으로 바꿀 때는 그 폴더에서 `git pull`.

**zip으로 받기**

1. `project-dashboard.zip`을 받아 압축을 풉니다.
2. `project-dashboard` 폴더를 `~/.claude/skills/` 아래에 둡니다 (윈도우: `C:\Users\<이름>\.claude\skills\`).
   팀 전체가 쓰려면 프로젝트 저장소의 `.claude/skills/`에 넣어도 됩니다.
3. Claude Code를 다시 열고 이렇게 요청합니다:
   > 이 엑셀로 대시보드 만들어줘 (파일 첨부 또는 경로)

## 들어 있는 것

| 경로 | 내용 |
|---|---|
| `SKILL.md` | Claude가 따르는 작업 순서 (데이터 살펴보기 → 역할 확인 → 빌드 → 수정 → 확인 → 보안) |
| `references/design.md` | 디자인 규칙: 색, 글자, 화면 구성, 그림 고르기, 드릴다운 |
| `assets/starter.html` | 설정(`CONFIG`)과 데이터(`DATA`)만 넣으면 동작하는 템플릿 |
| `assets/font-face.css` | Pretendard 한글 부분집합 (SIL Open Font License 1.1) |
| `scripts/build.py` | 템플릿 + 설정 + 데이터 → HTML 파일 하나 (`--fragment`, `--no-font`, `--forbid`) |
| `examples/` | 가상 수주 데이터 40건과 설정 예 |

직접 빌드해 보기:

```bash
python3 scripts/build.py --config examples/config.json --data examples/data.json --out example.html
```

## 주의

- 실데이터(고객사·계약 정보)가 든 대시보드는 공개 주소에 올리지 마세요. 시연용은 가명 데이터로 따로 만듭니다.
- 예시 데이터는 모두 가상입니다.

## 라이선스

- 글꼴 Pretendard: © 2023 Kil Hyung-jin, SIL Open Font License 1.1 (https://github.com/orioncactus/pretendard)

만든 사람 김응원 (Kim Eung Won) · DevOps팀
