# Mouse Moon AI Auto-Test Guide (`ai_client`)

**Mouse Moon 내장 로컬 MCP 서버 + Python 고속 러너 + AI 클라이언트**를 결합해 Windows 데스크톱 애플리케이션(MFC / Win32 / WPF / Electron 및 2D·3D 의료·전문 소프트웨어)의 자동 테스트를 구축·운영하기 위한 종합 가이드입니다.

---

## 1. 폴더 구성

```text
ai_client/
├── README.md                           # 본 문서 (자동 테스트 아키텍처·비교·프롬프트·실행 가이드)
├── SKILL.md                            # AI 클라이언트용 표준 운영 절차 스킬
├── mcp_client_config.example.json      # 로컬 MCP 클라이언트(Antigravity/Claude/Cursor 등) 연결 설정 예시
└── python_runner/                      # Python 고속 실행 SDK + Tier 1~3 계층형 오라클
    ├── README.md                       # Python 러너 및 GEMINI_API_KEY 안전 관리 가이드
    ├── mouse_moon_client.py            # mcp_runtime.json 자동 로드 + 24종 MCP Tool HTTP 래퍼
    ├── oracle.py                       # Tier 1(센서) -> Tier 2(로컬 비전) -> Tier 3(AI VLM/리뷰 번들)
    ├── report.py                       # JSON + Markdown 원자적 리포트 생성기
    ├── requirements.txt                # Pillow, pytest (선택)
    └── tests/
        ├── test_oracle_unit.py         # 오프라인 오라클 단위 테스트
        └── test_sandbox_e2e.py         # mouse_moon_sandbox 대상 고속 E2E 샘플 스위트
```

---

## 2. 핵심 아키텍처: 왜 `AI Client + Python + Mouse Moon`인가?

자동 테스트에서 가장 어려운 문제는 **① 비표준 GUI(MFC·3D 뷰어) 제어**, **② 실행 결과의 정확한 판정(오라클)**, **③ 반복 회귀 실행의 속도와 비용**, **④ 중간 사람 개입(Human-in-the-Loop)**입니다.

Mouse Moon 자동 테스트는 역할을 3계층으로 명확히 분리해 이 네 가지를 동시에 해결합니다.

```text
┌────────────────────────────────────────────────────────────────────┐
│ 1. AI Client (Authoring & Tier 3 Escalation)                       │
│   • SKILL.md 기반으로 Python 테스트 스크립트 작성·유지보수           │
│   • 실패(FAIL) 또는 시각 검토(NEEDS_AI_REVIEW) 증적만 선별 판정      │
│   • 사용자 개입(PAUSED_BY_USER) 시 4색 재개 방법 추천                │
└───────────────────────────────┬────────────────────────────────────┘
                                │ 스크립트 생성 / 실행 / 리포트 검토
                                ▼
┌────────────────────────────────────────────────────────────────────┐
│ 2. Python Runner (ai_client/python_runner)                         │
│   • Mouse Moon HTTP MCP API를 직접 호출해 체크포인트 단위 고속 실행 │
│   • Tier 1(센서/Diff/클립보드) -> Tier 2(로컬 ROI 비전) -> Tier 3   │
│   • 실행 결과 JSON + Markdown 리포트 원자적 저장                     │
└───────────────────────────────┬────────────────────────────────────┘
                                │ Streamable HTTP (127.0.0.1:47891/mcp, Bearer)
                                ▼
┌────────────────────────────────────────────────────────────────────┐
│ 3. Mouse Moon (Execution Arm & Universal Sensor)                   │
│   • 검증된 프로필 노드(Perm App/Title) + API 동적 노드(WINDOW_REL)  │
│   • SendInput 정밀 입력, 체크포인트 연속 실행, 서브 창 대기·바인딩  │
│   • 옵션형 화면 캡처(bring_to_front), diff_ratio, is_hung,          │
│     process_alive, new_windows, read_clipboard, show_hud_message   │
│   • 트랙볼/키보드 개입 즉시 양보 및 4색 고정 재개 배지              │
└────────────────────────────────────────────────────────────────────┘
```

---

## 3. 3자 비교: 기존 자동화 툴 vs. AI Client 단독 vs. AI + Python + Mouse Moon

| 비교 항목 | 기존 자동화 툴<br>(UIA / pywinauto / WinAppDriver / 단순 매크로) | AI Client 단독<br>(Computer Use / 비전 에이전트) | **AI Client + Python + Mouse Moon** |
| :--- | :--- | :--- | :--- |
| **속도 · 반복 실행 비용** | 빠르고 0원 | **느리고 비쌈** (매 클릭마다 스크린샷 전송 + LLM 추론 왕복) | **초고속 · 최소 비용** (Python이 체크포인트 단위로 0원 실행, AI는 제작·예외 시에만 호출) |
| **클릭 정확도 · 재현성** | UIA 요소가 잡히면 정확, 좌표 스크립트는 창 이동 시 깨짐 | VLM이 매번 픽셀 추측 → 작은 버튼/툴바에서 오클릭 및 비결정성 발생 | **1px 수준 재현성** (`Perm App/Title` DPI 100% 앵커 + `WINDOW_RELATIVE` 상대 좌표) |
| **MFC · 3D 의료 뷰어 대응** | **매우 취약** (UIA 트리 누락, OpenGL/VTK/DirectX 캔버스 인식 불가) | 화면 기반이라 가능하지만 느리고 오클릭 잦음 | **완벽 지원** (UIA 비의존: 창 핸들·서브 창 제목·상대 좌표·픽셀 Diff 기반) |
| **오라클(결과 판단)** | 규칙 밖의 시각 오류·예기치 못한 팝업 판정 어려움 | 유연하지만 매 스텝 호출 비용이 과다 | **3단계 계층형 오라클** (85% Tier 1 센서 + 10% Tier 2 로컬 비전 + 5% Tier 3 AI 에스컬레이션) |
| **사람-AI 협업 (반자동 QA)** | 불가 또는 매우 제한적 | 사람 마우스 개입 시 **AI와 커서 충돌** 후 테스트 깨짐 | **네이티브 지원** (트랙볼 데드존/키보드 개입 즉시 양보 → 4색 추천 배지 → `Ctrl+Shift+R` 재개 + `Wait For` + `show_hud_message`) |
| **UI 변경 시 유지보수** | 개발자가 셀렉터/스크립트 코드 직접 수정 필요 | 매번 재추론 (프롬프트 수정) | 비개발자(QA)가 **Mouse Moon 핀 드래그**만으로 복구하거나 AI가 실패 증적 보고 스크립트 자동 보정 |
| **보안 · 폐쇄망 대응** | 오프라인 가능 | 클라우드 LLM 상시 연결 필수 | **폐쇄망 100% 동작** (Tier 1+2 오프라인 완결, `127.0.0.1` + Bearer 토큰 + 기본 OFF + `ESC` 비상 정지) |

> **요약**: 기존 툴은 **오라클·비표준 GUI·사람 개입**에 약하고, AI 단독은 **속도·비용·재현성**에 약합니다.  
> **AI(작성·최종 판단) + Python(고속 실행·계층형 오라클) + Mouse Moon(정밀 실행·범용 센서·사람 협업)** 조합이 두 진영의 장점만 결합합니다.

---

## 4. 핵심 개념 및 설계 요약

### 4.1 3단계 계층형 오라클 (Tiered Oracle)

| 단계 | 판정 항목 | 속도 / 비용 | 동작 조건 |
| :--- | :--- | :--- | :--- |
| **Tier 1 (결정적 센서)** | `send_input_ok`, `process_alive`, `is_hung`, `new_windows`, `diff_ratio`, `changed_bbox_px`, `read_clipboard`, 창 제목 | `< 1 ms` / **0원** | 모든 케이스 기본 실행 |
| **Tier 2 (로컬 비전)** | Pillow 기반 ROI 대표 색상 커버리지, 골든 이미지 유사도 비교 | `50~200 ms` / **0원** | ROI 시각 검증 지정 시 (오프라인) |
| **Tier 3 (AI 에스컬레이션)** | Gemini VLM API 직접 판정 **또는** `NEEDS_AI_REVIEW` 증적 번들 생성 | `1~3초` / 최소 비용 | 명시적 시각 체크포인트 **또는** Tier 1/2 실패 시에만 발동 |

### 4.2 시나리오 · 케이스 · 매크로 · 세션 관계
- **프로필 (`.json`)**: 창별 영구 노드(`Perm App`, `Perm Title`)와 재사용 가능한 매크로 저장.
- **Test Case / Test Scenario (N:M 구조)**: 케이스 단위로 재사용 가능한 단위 테스트를 정의하고, 시나리오가 케이스 목록과 파라미터 오버라이드를 조합해 실행.
- **세션 (`session_start` ~ `session_end`)**: 단일 실행 잠금, 스텝 진행 단계(`BEFORE_ACTION`/`DURING_ACTION`/`AFTER_ACTION_WAIT`) 추적, 종료 시 API 동적 노드 자동 회수(`cleanup_nodes: true`).

### 4.3 사용자 개입 (`PAUSED_BY_USER`) 및 인터랙티브 대기
- **사용자 입력 대기 스텝(`Wait For`)**: `LEFT_CLICK`, `ANY_CLICK`, `DRAG_DROP`, `ENTER_KEY`, `DIALOG_CLOSE` 실행 직전에 `show_hud_message`로 상단 안내 배너를 표시하고, 입력 완료 시 자동 숨김.
- **예기치 못한 개입**: 자동화 실행 중 사용자가 트랙볼(데드존 `10px` 이상)을 움직이거나 키를 누르면 즉시 `PAUSED_BY_USER`로 제어권을 양보. AI가 4색 추천(`Retry Step` 🟢 / `Next Step` 🔵 / `Restart Case` 🟡 / `Abort Case` 🔴)을 상단 고정 배지에 표시하고 사용자가 `Ctrl + Shift + R` 또는 배지 클릭으로 안전하게 재개.

### 4.4 보안 및 API 키 격리 원칙
- **Mouse Moon MCP 서버**: 기본 `OFF`, `127.0.0.1` 루프백 전용, 상수 시간 Bearer 토큰 인증, 브라우저 `Origin`/`Host` 헤더 `403` 차단.
- **`GEMINI_API_KEY` 격리**: 프로젝트 폴더나 `ai_client/` 내부에는 절대 저장하지 않으며, `oracle.py`는 아래 순서로만 읽습니다.
  1. Windows 사용자 환경변수 `GEMINI_API_KEY` *(권장)*
  2. 로컬 전용 파일 `%LocalAppData%\MouseMoon\ai_oracle.json` (`{"gemini_api_key": "...", "gemini_model": "gemini-2.5-flash"}`)
  3. 둘 다 미설정 시: Tier 1·2는 오프라인 정상 동작, Tier 3 대상만 `%LocalAppData%\MouseMoon\test_reports\`에 `NEEDS_AI_REVIEW` 증적 PNG+JSON으로 저장해 AI 클라이언트가 후속 검토.

---

## 5. AI 클라이언트용 Python 테스트 스크립트 생성 프롬프트 예시

로컬 MCP 클라이언트(Antigravity, Claude Desktop, Cursor 등)에 `mouse-moon` MCP 서버를 연결한 뒤 아래 프롬프트를 사용하세요.

### 예시 1. 대상 앱 탐색 → Python E2E 스크립트 자동 생성 및 실행
```text
ai_client/SKILL.md와 ai_client/python_runner SDK(mouse_moon_client.py, oracle.py, report.py)를 참고해서
현재 실행 중인 `Mouse Moon Sandbox` 창을 대상으로 Python 자동 테스트 스크립트를 작성하고 실행해 줘.

[요구사항]
1. `list_windows`와 `observe_window(hwnd, capture: true, bring_to_front: true)`로 화면을 먼저 확인하고
   버튼/컨트롤의 상대 좌표(WINDOW_RELATIVE)를 정확히 산출해.
2. 아래 3개 테스트 케이스를 포함하는 Python 스크립트를 작성해 줘:
   - Case 1 (클릭 & Diff): Reset All -> Left Click 2회 -> Copy State -> Tier 1(left=2, diff_ratio>0) + Tier 2(상단 상태 표시등 색상) 검증
   - Case 2 (스크롤 선택): ComboBox 하위 항목 선택 + ListBox 스크롤 후 더블클릭 -> Tier 1(combo, list, list_dbl>=1) 검증
   - Case 3 (모달 서브 다이얼로그): Open Sub Dialog 클릭 -> `Sandbox Sub-Task Dialog` 감지 -> 필터 체크박스 토글 후 Confirm -> Tier 1(sub_confirmed=1, 창 닫힘) 검증
3. 모든 케이스는 실패 시에만 Tier 3로 에스컬레이션하도록 `tier3_ai_expectation_t(mp_always_invoke_flag=False)`를 설정하고,
   `report_builder_t`로 JSON/Markdown 리포트를 저장해.
4. 작성한 Python 스크립트를 실행하고, `NEEDS_AI_REVIEW`나 `FAIL`이 있으면 해당 증적 PNG를 직접 열어 최종 판정까지 완료해 줘.
```

### 예시 2. 인터랙티브 `Wait For` + `show_hud_message` 포함 반자동 테스트 스크립트 생성
```text
ai_client/python_runner SDK를 사용해서 사람과 협업하는 ROI 드래그 테스트 Python 스크립트를 작성해 줘.

[시나리오]
1. `Mouse Moon Sandbox` 창을 전면 활성화(`bring_to_front: true`)하고 `Reset All` 클릭.
2. `client_Show_hud_message(title="ROI 지정 안내", message="Anchor A에서 Anchor B로 마우스를 드래그해 주세요", level="ACTION")` 호출.
3. ROI 캔버스에 `MOVE_ONLY` + `wait_type="DRAG_DROP"` 스텝을 실행해 사용자의 드래그 완료를 대기.
4. 완료 후 `Copy State to Clipboard` 클릭 -> Tier 1에서 `roi=(` 포함 여부 검증,
   Tier 2에서 ROI 캔버스 내 민트색 선택 사각형 존재 여부 검증,
   실패 시 Tier 3 에스컬레이션 및 리포트 저장.
```

### 예시 3. 실패 리포트 기반 자동 원인 분석 및 스크립트 보정
```text
%LocalAppData%\MouseMoon\test_reports\ 에 생성된 가장 최근 JSON 리포트와 증적 PNG를 확인해 줘.
1. `FAIL` 또는 `NEEDS_AI_REVIEW` 케이스의 증적 이미지를 보고 "실제 앱 버그"인지 "UI 좌표/타이밍 변경(오탐)"인지 판별해 줘.
2. 좌표나 대기 시간 문제라면 해당 Python 테스트 스크립트를 수정하고 다시 실행해 PASS를 확인해 줘.
```

---

## 6. 테스트 실행 방법 (`mouse_moon_sandbox` & `mouse_moon_tests`)

### 6.1 `mouse_moon_sandbox` (테스트 대상 데모 앱)로 E2E 테스트하기

`mouse_moon_sandbox`는 사내 기밀 소프트웨어 없이도 Mouse Moon MCP와 Python 러너의 모든 기능을 검증할 수 있는 전용 WPF 타깃 앱입니다.

**포함된 6개 검증 영역:**
1. **클릭 & Diff**: `Left Click`, `Double Click`, `Right Click` 카운터 및 시각 변화
2. **키보드 & 클립보드 & 제목 변경**: 텍스트 입력/Enter 제출, `Copy State to Clipboard`(`SANDBOX_STATE ...` 문자열 출력), `Toggle Title (#1/#2)`(`Perm App` 테스트), `Reset All`
3. **서브 창 & 프로세스 헬스**: `Open Sub Dialog (Modal)`(`Sandbox Sub-Task Dialog`), `Open Inspector (Modeless)`(`Sandbox Modeless Inspector`), `Simulate Freeze (3s)` / `Simulate Hung (6s)`(`is_hung` 감지)
4. **인터랙티브 ROI 드래그 캔버스**: 격자 + `Anchor A`/`Anchor B` 마커 위 드래그 선택(`Wait For: DRAG_DROP`, `show_hud_message`)
5. **스크롤 가능한 `ComboBox` & `ListBox`**: 각 30개 항목 스크롤·선택·더블클릭
6. **실시간 이벤트 로그**: 모든 동작의 타임스탬프 기록

**실행 순서:**
1. `mouse_moon.exe` 실행 → 시스템 트레이 우클릭 → **`MCP Server: ON`** 선택.
2. `mouse_moon_sandbox` 실행 (공개된 소스로 바로 빌드·실행 가능):
   ```powershell
   dotnet run --project mouse_moon_sandbox
   ```
3. 터미널에서 Python 고속 E2E 스위트 실행 (`pytest` 없이도 바로 실행 가능):
   ```powershell
   python ai_client\python_runner\tests\test_sandbox_e2e.py
   ```
   *(pytest가 설치된 경우: `pytest -v ai_client\python_runner\tests\test_sandbox_e2e.py`)*
4. 실행 완료 후 `%LocalAppData%\MouseMoon\test_reports\`에 생성된 `.md` / `.json` 리포트 확인.

### 6.2 Python 오라클 오프라인 단위 테스트 (`test_oracle_unit.py`)
`mouse_moon`이나 `mouse_moon_sandbox`를 띄우지 않고도 Tier 1/2/3 오라클과 원자적 리포트 로직만 1초 만에 검증할 수 있습니다.
```powershell
python ai_client\python_runner\tests\test_oracle_unit.py
```

### 6.3 `mouse_moon_tests` (C# xUnit 자동 회귀 테스트 — 개발자 내부 솔루션 전용)
> **참고**: `mouse_moon_tests`는 `mouse_moon` 본체 소스를 직접 참조하는 화이트박스 회귀 테스트로, **공개 GitHub 저장소에는 포함되지 않으며 개발자 내부 솔루션에서만 실행**합니다. 외부 환경에서의 End-to-End 검증은 위 6.1(`mouse_moon_sandbox` + `test_sandbox_e2e.py`)과 6.2(`test_oracle_unit.py`)를 사용하세요.

Mouse Moon 본체의 MCP 서버·보안·세션 상태 머신·프리뷰 만료·로거·창 필터를 0.5초 내에 자동 검증합니다. *(실행 중인 `mouse_moon.exe`와 충돌하지 않도록 임시 포트를 사용하며 기존 `mcp_runtime.json`을 자동 백업·복원합니다.)*

- **Visual Studio에서 실행**:
  - 메뉴 **테스트(Test) → 테스트 탐색기(Test Explorer)** (`Ctrl + E, T`) → **모든 테스트 실행** (`Ctrl + R, A`)
- **터미널에서 실행** (솔루션 루트 폴더):
  ```powershell
  # 전체 회귀 테스트 실행 (Debug)
  dotnet test

  # 상세 테스트명 출력
  dotnet test --verbosity normal

  # Release 구성 검증 (publish.bat 배포 전 점검)
  dotnet test -c Release

  # 특정 테스트 클래스만 실행 (예: MCP 서버 테스트)
  dotnet test --filter "FullyQualifiedName~mcp_server_tests_t"
  ```

---

## 7. 참고 문서
- AI 클라이언트 표준 운영 스킬: [SKILL.md](./SKILL.md)
- MCP 클라이언트 연결 JSON 예시: [mcp_client_config.example.json](./mcp_client_config.example.json)
- Python 러너 및 API 키 설정 상세: [python_runner/README.md](./python_runner/README.md)

