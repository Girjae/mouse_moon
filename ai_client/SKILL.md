---
name: mouse-moon-autotest
description: Mouse Moon 내장 로컬 MCP 서버를 이용해 Windows 데스크톱(MFC/Win32/WPF/Electron 및 의료용 2D/3D 소프트웨어) 자동 테스트 시나리오를 실행하고, 시각·상태 증거 기반 오라클 판정 및 사용자 개입(트랙볼/키보드) 재개를 수행한다.
---

# Mouse Moon Auto-Test Operator Skill

이 스킬은 AI 클라이언트가 **Mouse Moon MCP 서버**(`mouse-moon`)를 제어해 자동 테스트를 운영하고 Pass/Fail 오라클 판정을 수행하기 위한 표준 절차이다.

## 1. 사전 연결 확인

1. 대상 Windows PC에서 Mouse Moon이 실행 중이고, 트레이 메뉴에서 **`MCP Server: ON`** (또는 `--mcp` CLI 인자) 상태여야 한다.
2. 접속 정보 확인 위치:
   - 고정 토큰 설정: `%LocalAppData%\MouseMoon\mcp_config.json`
   - 실행 중 런타임 정보: `%LocalAppData%\MouseMoon\mcp_runtime.json` (`endpoint`, `token`, `port`, `pid`)
3. 테스트 시작 전 `get_status`를 호출해 버전, 관리자 권한 여부(`is_admin`), 현재 프로필, 활성 세션 유무를 확인한다.

---

## 2. 핵심 역할 분리 원칙

- **Mouse Moon**: 정밀 실행기(노드·매크로·동적 노드·`SendInput`) + 범용 센서(옵션형 화면 캡처, 전/후 픽셀 `diff_ratio`/`changed_bbox`, `is_hung`, `process_alive`, 신규 다이얼로그 감지).
- **AI 클라이언트(본 에이전트)**: Test Scenario / Test Case 오케스트레이션, 화면 저장 여부 결정, 기대 결과(`oracle`) 기반 Pass/Fail 판정, 가변 로딩 대기, 사용자 개입 시 재개 방법 추천.

---

## 3. 표준 실행 워크플로우

### 단계 1: 시나리오 & 케이스 로드 (클라이언트 측)
1. 실행할 시나리오 파일(`scenarios/*.yaml`)을 읽고, 참조된 각 `case_id`의 테스트 케이스 파일(`cases/**/*.yaml`)을 로드한다.
2. 시나리오의 `override` 파라미터를 각 케이스의 `defaults`에 병합한다.
3. `session_start(scenario_label, trackball_deadzone_px, auto_cleanup_nodes: true)`로 테스트 세션을 시작한다. *(이미 활성 세션이 있으면 먼저 확인 후 필요 시 `session_end`로 정리)*

### 단계 2: 프로필 전환 및 매크로 장착
1. 케이스에 지정된 `profile`이 현재 로드된 프로필(`get_status.current_profile_path`)과 다르면 `load_profile(path)`를 호출한다.
2. `list_nodes`, `list_macros`로 대상 노드 상태(`ACTIVE` / `DORMANT`)와 매크로 스텝 구성을 확인한다.
3. `session_load_macro(session_id, macro_name, case_label, checkpoint_step_indices?)`로 케이스의 매크로를 장착한다.

### 단계 3: 사용자 입력 대기(`Wait For`) 안내 메시지 표시
- `list_macros` 결과에서 실행할 스텝의 `wait_type`이 `TIME_MS`가 아닌 경우(`LEFT_CLICK`, `ANY_CLICK`, `DRAG_DROP`, `ENTER_KEY`, `DIALOG_CLOSE`):
  - **스텝 실행 직전에 `show_hud_message`를 호출**해 사용자가 화면에서 무엇을 해야 하는지 명확히 안내한다.
  - 기본값(`duration_ms: 0`, `auto_clear_on_step_complete: true`)을 사용하면 사용자가 입력을 마쳐 스텝이 완료되는 즉시 배너가 자동으로 사라진다.
  ```json
  {
    "title": "AI 안내 · DICOM 이미지 선택",
    "message": "DICOM 이미지를 선택해 주세요",
    "level": "ACTION"
  }
  ```

### 단계 4: 스텝 / 체크포인트 실행 및 관측
- **단일 스텝 검증**: `session_step_next(session_id, capture_options)` 사용.
- **연속 스텝(드롭다운 메뉴 열기 → 항목 선택 등 중간 끊김 방지)**: `session_run_to_checkpoint(session_id, stop_at_step_index?, stop_on_new_dialog: true, capture_options)` 사용.
- **권장 `capture_options`**:
  ```json
  {
    "capture": true,
    "include_base64": true,
    "compute_diff": true,
    "capture_new_dialogs": true,
    "save_path": "시나리오에서 save_evidence=true일 때만 파일 경로 지정"
  }
  ```
- **화면 저장 판단**: 시나리오에 `save_evidence: true`이거나 **FAIL / 예상치 못한 팝업 발생 시**에만 `save_path`를 지정해 증적 PNG를 저장한다.

### 단계 5: 오라클(Pass / Fail) 판정 규칙
매 체크포인트 또는 케이스 종료 시 아래 항목을 순서대로 검증한다.
1. **시스템 헬스 (하드 실패 조건)**:
   - `send_input_ok == false` → UIPI 권한 차단(관리자 권한 필요) 가능성으로 즉시 경고/FAIL.
   - `target_window.process_alive == false` → 앱 크래시(FAIL).
   - `target_window.is_hung == true` → 앱 응답 없음/프리징(FAIL).
2. **가변 로딩 처리 (의료 영상·대용량 처리)**:
   - 캡처 이미지에 로딩바/스피너/진행 표시가 보이면 바로 FAIL 처리하지 말고, 케이스의 `loading_rule` 한도 내에서 `session_observe_only(session_id, wait_ms: 2500, capture_options)`를 반복 호출해 완료 여부를 재확인한다.
3. **시각·변화량 검증**:
   - `diff.diff_ratio`와 `diff.changed_bbox_px`로 실제 UI 변화가 있었는지 확인한다(`diff_ratio == 0`인데 변화가 기대된 경우 무반응 실패 의심).
   - `new_windows` 및 `new_dialog_*` 이미지에 오류/경고 팝업이 있는지 확인한다.
   - 케이스의 `oracle.must_pass` 모든 항목을 이미지·창 제목·클립보드(`read_clipboard`)로 최종 대조한다.

### 단계 6: 동적 UI 대응 (프로필에 없는 버튼/영역)
- 초기 화면 탐색 시 대상 창이 다른 창 뒤에 가려져 있을 수 있으므로 `observe_window(hwnd, capture: true, bring_to_front: true)`로 전면 활성화 후 캡처한다.
- 화면 캡처에서 프로필에 등록되지 않은 버튼이나 영상 내부 좌표를 눌러야 할 때:
  1. 대상 창 이미지에서 목표 지점의 상대 비율(`rel_x`, `rel_y` ∈ `0.0 ~ 1.0`)을 산출한다.
  2. `create_node(session_id, name, coord_mode: "WINDOW_RELATIVE", hwnd, rel_x, rel_y, tag: case_id, hud_visible: false)`로 임시 노드를 생성한다.
  3. `session_run_action(session_id, node_id, action_type, capture_options)`로 실행·관측한다.
  4. 케이스 종료 시 `cleanup_session_nodes(session_id, tag: case_id)`로 정리한다.

---

## 4. 사용자 개입 (`PAUSED_BY_USER`) 대응 프로토콜

실행 응답에서 `session.state == "PAUSED_BY_USER"`가 반환되면(사용자가 트랙볼을 움직이거나 키를 입력함), 아래 순서로 **반드시** 대응한다.

1. **현재 화면 확인**: `session_observe_only(session_id, wait_ms: 500, capture_options: { capture: true, compute_diff: true, capture_new_dialogs: true })`로 사용자 조작 직후 화면을 확인한다.
2. **4가지 재개 방법 중 최적안 결정**:
   - `RETRY_STEP` (🟢 초록): `step_phase == "BEFORE_ACTION"`이거나 사용자가 화면 상태(뷰 회전 등)만 잠깐 건드려 현재 스텝 재시도가 안전할 때.
   - `NEXT_STEP` (🔵 파랑): 사용자가 팝업 확인이나 클릭 동작을 직접 완료해 현재 스텝을 건너뛰고 다음으로 가면 될 때.
   - `RESTART_CASE` (🟡 노랑): 사용자가 메뉴를 닫거나 다른 창으로 이동해 현재 케이스의 매크로를 Step 0부터 다시 시작하는 것이 안전할 때.
   - `ABORT_CASE` (🔴 빨강): 치명적 오류 팝업이 떴거나 현재 케이스를 중단/건너뛰어야 할 때.
3. **Mouse Moon 배지에 추천 전송**:
   - `session_set_resume_recommendation(session_id, action, from_step, reason)` 호출 → 화면 상단 고정 배지에 색상과 1줄 사유가 즉시 표시된다.
4. **사용자 승인 대기**:
   - `session_get_state(session_id, wait_for_user_resume_ms: 30000)`으로 사용자의 `Ctrl+Shift+R` 또는 배지 클릭을 기다린다(타임아웃 시 상태가 여전히 `PAUSED_BY_USER`이면 필요에 따라 재대기).
5. **승인 결과에 따라 재개/중단**:
   - `state == "RESUME_APPROVED"` → `session_resume(session_id, from_step: user_resume_approval.from_step, execute_immediately: true, capture_options)`로 재개.
   - `state == "ABORTED"` → 현재 케이스를 `ABORTED/SKIPPED`로 기록하고 시나리오의 `on_fail` 정책에 따라 다음 케이스로 이동하거나 종료.

---

## 5. 종료 및 리포트 규칙

1. 시나리오가 성공·실패·중단 어느 경로로 끝나든 **반드시 `session_end(session_id, cleanup_nodes: true)`를 호출**해 동적 노드와 실행 잠금을 해제한다.
2. 문제가 발생한 경우 `get_recent_logs(limit: 50, min_level: "WARN")`를 조회해 Mouse Moon 내부 경고/오류 로그를 실패 리포트에 첨부한다.
3. 최종 결과는 케이스별 `ID / 이름 / PASS·FAIL·ABORTED / 소요시간 / 판단 근거 / 저장된 증적 이미지 경로` 표로 정리해 사용자에게 보고한다.

---

## 6. 고속 회귀 테스트 모드 (AI 스크립트 작성 → Python 실행 → Tier 1~3 오라클)

반복 회귀 테스트나 다수 케이스를 빠르게 실행할 때는 AI가 매 스텝 MCP를 직접 호출하는 대신, **`ai_client/python_runner/` SDK를 사용하는 Python 테스트 스크립트를 작성·실행**하는 방식을 우선 권장한다.

1. **스크립트 작성**:
   - `python_runner.mouse_moon_client_t`: `%LocalAppData%\MouseMoon\mcp_runtime.json`에서 엔드포인트·토큰을 자동 로드해 Mouse Moon MCP 도구를 초고속 HTTP 호출한다.
   - `python_runner.oracle_engine_t`: 계층형 오라클을 적용한다.
     - **Tier 1 (결정적 센서)**: `send_input_ok`, `process_alive`, `is_hung`, `new_windows`, `diff_ratio`, `read_clipboard`, 창 제목 검증 (0ms, 비용 0).
     - **Tier 2 (로컬 비전)**: Pillow 기반 ROI 대표 색상 커버리지 및 골든 이미지 유사도 비교 (오프라인, 비용 0).
     - **Tier 3 (선택적 AI VLM 에스컬레이션)**: 명시적 시각 판정 체크포인트이거나 Tier 1/2에서 실패한 경우에만 발동한다.
       - `GEMINI_API_KEY` 환경변수 또는 `%LocalAppData%\MouseMoon\ai_oracle.json`에 키가 있으면 Gemini API로 자동 판정한다.
       - 키가 없으면 `%LocalAppData%\MouseMoon\test_reports\`에 증적 PNG와 `NEEDS_AI_REVIEW` 번들을 저장한다.
   - `python_runner.report_builder_t`: 실행 결과를 JSON + Markdown 표로 원자적 저장한다.
2. **실행 및 후속 검토**:
   - Python 스크립트 실행 후 생성된 리포트 JSON을 읽어, 상태가 `NEEDS_AI_REVIEW` 또는 `FAIL`인 케이스의 증적 PNG만 AI 클라이언트가 직접 열어 최종 PASS/FAIL 판정 및 원인 분석을 완료한다.
3. **시크릿 보안 규칙**:
   - `GEMINI_API_KEY` 등 API 키는 절대로 프로젝트 폴더나 `ai_client/` 내부에 기록하지 말고, Windows 환경변수 또는 `%LocalAppData%\MouseMoon\ai_oracle.json`에만 보관한다.


