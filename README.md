# Mouse Moon

## A node-based cursor teleportation utility for Windows

---

## 스크린 샷

![screen shot](./document/mouse_moon_screenshot.png)

---

## 소개

**Mouse Moon**은 마우스 커서를 원하는 위치로 빠르게 이동시킬 수 있는 **Quick Warp (Teleport)** 기능을 제공하는 Windows 유틸리티입니다.

사용자가 바탕화면 또는 원하는 윈도우 위에서 `Ctrl + Shift + 좌클릭`하면 해당 위치에 **Regional Node** (이후 노드)가 생성됩니다.

각 노드는 하나의 **Branch Node** (이후 브랜치 노드)를 가집니다.

활성화된 윈도우 내부에서 브랜치 노드는 현재 마우스 커서를 따라 이동합니다. 반면, 바탕화면에 생성된 노드의 브랜치 노드는 기본 위치에 고정됩니다.

사용자는 노드를 자유롭게 드래그하여 이동시킬 수 있습니다. 또한 커서를 Node 또는 브랜치 노드 위에 위치시키면 팝업 메뉴가 표시되며, 메뉴를 통해 다양한 기능을 사용할 수 있습니다.

### 이런 작업에 유용합니다

1. **MS Word 작업 중 YouTube 광고 건너뛰기**: MS Word로 문서를 작성하는 도중 YouTube 광고가 나오면, 매크로 한 번으로 광고를 끄거나 건너뛴 뒤 즉시 MS Word의 원래 위치로 복귀해 편집을 이어갈 수 있습니다.
2. **MS Word 캡션 추가 및 스타일 자동 변경**: MS Word로 작업할 때 매크로를 이용해 캡션을 추가하고 원하는 캡션 스타일로 변경한 뒤, 흐름이 끊기지 않고 바로 편집을 계속할 수 있습니다.

---

## 주요 기능

- Quick Warp (마우스 순간 이동 및 노드 직접 클릭 창 활성화)
- Node Macro (다중 마우스/키보드 스텝, 인터랙티브 `Wait For` 대기 및 스마트 다이얼로그 감지·복귀)
- 영구 노드 프로필 저장/열기, 앱 재실행 및 독립 서브 창 자동 복원(`DORMANT` 동적 바인딩)
- HUD 테마 시스템(트레이 우클릭 `Theme`: `Classic`/`Vivid`/`Rainbow` 노드별 다색/`Custom` 색상 다이얼로그 및 외부 `themes.json` 확장)
- 내장 로컬 MCP 서버 기반 AI 자동 테스트 연동(세션·체크포인트 실행, 사용자 개입 일시정지/재개, 옵션형 화면 관측, Python 고속 러너 및 Tier 1~3 계층형 오라클) *(v2.3.1 테스트 기능)*
- 비동기 진단 파일 로깅(5 MB 롤링·7일 보관), 시스템 트레이 상주, 키보드 팝업 제어 및 Windows 자동 실행

---

## 사용 방법

### 1. 노드 생성

바탕화면 또는 원하는 윈도우 위에서 `Ctrl + Shift + 좌클릭`하면 해당 위치에 노드가 생성된다. 하나의 윈도우에도 여러 개의 노드를 자유롭게 생성할 수 있다.

### 2. 노드 이동

생성된 노드는 드래그하여 원하는 위치로 이동할 수 있다.

### 3. 메뉴 표시

커서를 Node 또는 브랜치 노드 위에 잠시 멈추거나 `Ctrl + Shift + M`을 누르면 팝업 메뉴가 표시된다.

### 4. 메뉴 구성

팝업 메뉴는 다음 영역으로 구성된다.

- WARP TARGETS (노드 목록)
- MACROS (등록된 매크로가 있을 때 표시)
- SYSTEM SETTINGS

---

## Node List

WARP TARGETS의 특정 항목 위에 커서를 일정 시간 동안 위치시키거나 좌클릭(또는 `Enter`)하면 커서가 해당 노드 위치로 순간 이동한다.

---

## Settings

### Macro mgmt

이름 있는 매크로를 생성·편집·삭제한다. 마우스 클릭/이동, 키보드 단축키(`shortcuts.json` 프리셋 포함), 인터랙티브 `Wait For`(`Dialog Close`, `Click (L/R)`, `Left Click`, `Enter Key`, `Drag Drop (Selection)`) 및 예약된 대기(`Standby`) 노드를 복수 스텝으로 조합할 수 있다.

### Delete Node

선택된 노드를 삭제한다. (`Ctrl + Shift + M`으로 연결된 노드 없이 팝업을 연 경우 비활성화된다.)

### Rename Node

선택된 노드의 이름을 변경한다.

### Delete All Nodes

모든 노드를 삭제한다.

### Resp. Time

WARP TARGETS 항목 위에 커서를 위치했을 때 Quick Warp가 실행되기까지의 반응 시간(`Low` / `Medium` / `High`)을 설정한다.

### Satellite

Quick Warp 동작 방식을 설정한다.

- ON: 브랜치 노드(마지막 작업 커서) 위치로 이동
- OFF: 노드 기본 위치로 이동

### Nodes (Show / Hide)

화면의 모든 지역 노드 핀과 브랜치 표시 여부를 한 번에 전환한다(기본값: `Show`). `Hide` 상태에서도 `Free Branch` 또는 `Ctrl + Shift + M` 팝업을 통해 `WARP TARGETS`, `MACROS`, `Nodes: Show` 복원을 계속 사용할 수 있다.

### Ghost Line

노드와 브랜치 노드를 연결하는 선의 표시 여부를 설정한다(기본값: `OFF`).

### Free Branch

거점 노드가 없는 창이나 바탕화면(또는 `Nodes: Hide` 상태)에서도 커서를 대각선 오프셋으로 추종하는 독립 브랜치 노드의 활성화 여부를 설정한다(기본값: `ON`). 호버 시 비연결 팝업 메뉴를 바로 열 수 있다.

### Exit

Mouse Moon을 종료한다.

---

## 단축키

- `Ctrl + Shift + Q`: Quick Warp 활성화/비활성화
- `Ctrl + Shift + 좌클릭`: 커서 위치에 노드 생성
- `Ctrl + Shift + M`: 현재 커서 위치에 팝업 메뉴 표시
- `Ctrl + Shift + R`: 자동 테스트 중 사용자 개입 일시정지 시 AI 추천 재개 승인
- 팝업 메뉴 내 `↑` / `↓`: 항목 선택 이동
- 팝업 메뉴 내 `←` / `→`: 설정 값 변경 (`Resp. Time`, `Satellite`, `Nodes`, `Ghost Line`, `Free Branch`)
- 팝업 메뉴 내 `Enter` / `ESC`: 선택 항목 실행 / 팝업 닫기 (매크로 실행 중 `ESC`는 비상 정지)

참고:

프로그램 종료는 팝업 메뉴 또는 시스템 트레이 아이콘 우클릭 메뉴의 **Exit**를 선택한다. 메인 창과 바탕화면 노드는 별도 저장 없이 기본 프로필(`mouse_moon_profile.json`)에 자동 저장되며, 자동 테스트용 프로필은 트레이의 **MCP Server** 섹션에 있는 **Export Test Profile...**, **Load Test Profile...** 으로 관리할 수 있다(자동 테스트 종료 시 기본 프로필로 자동 복귀). 관리자 권한으로 실행된 앱 위에서 사용하려면 **Restart as Admin**을 선택한다. 진단 상세 로그는 **Debug Log**, 내장 로컬 MCP 서버는 **MCP Server** 메뉴로 켜고 끌 수 있다.

---

## 변경 이력

### v2.3.1 (Latest)

- **HUD 오버레이 `Topmost` Z-Order 자동 복구**: YouTube 전체화면 전환·브라우저·Windows 쉘 이벤트 등으로 오버레이 창(`Topmost="True"`)이 일반 앱 창 뒤로 밀려 거점 노드가 보이지 않던 문제를 수정했다. 50ms 창 동기화 루프와 노드 생성·텔레포트 직후에 `WS_EX_TOPMOST` 상실 또는 타 앱 창의 상위 침범을 감지해 `SetWindowPos(HWND_TOPMOST, SWP_NOACTIVATE)`로 포커스 방해 없이 즉시 최상단으로 복구한다(모달/트레이 메뉴·작업표시줄과의 충돌 및 쿨다운 방어 포함).
- **오버레이·가림 진단 로그 보강**: 오버레이 Topmost 복구 발생 시 `[WARN]` 로그(`overlay_topmost_restored`)를 기록하고, `Debug Log: ON` 상태에서 노드의 `occluded` 가림 상태가 바뀔 때 원인 창(`anchor_hit_hwnd`, `anchor_hit_class`)을 `[DEBUG]` 로그로 남기도록 추가했다.
- **`Alt + PrintScreen` 단축키 캡처 및 공용 프리셋 지원**: Windows가 `Print Screen` 계열 키를 `WM_KEYUP`으로만 전달해 키 조합 입력칸에 등록되지 않던 문제를 `PreviewKeyUp` 보완으로 해결했고, 공용 프리셋에 `Capture Window (Alt + PrintScreen)` / `Capture Screen (PrintScreen)`을 추가했다.
- **매크로 `After Macro: Stay` 최종 위치 이동 보강**: `Stay` 정책 완료 시 같은 창 연속 `Key Combo` 스텝이나 인터랙티브 대기 이후에도 커서가 매크로 최종 동작 노드 위치로 확실히 이동·동기화되도록 개선했다.
- **팝업 메뉴 `Clear Window Nodes` 추가**: `SYSTEM SETTINGS`의 `Delete All Nodes` 바로 위에 현재 선택된 노드의 창(또는 바탕화면)에 있는 모든 노드를 일괄 삭제하는 `Clear Window Nodes` 항목을 추가했다.
- **트레이 아이콘 디자인 변경**: 기존 우상향 화살표 로고를 좌상향 마우스 커서와 우하단 꼬리 끝을 뒤따르는 작은 브랜치 점 형태로 변경했다.

### v2.3.0

- **HUD 테마 기능 추가 (`Theme`)**:
  - 시스템 트레이 우클릭 메뉴에 `Theme` 서브메뉴를 추가해 거점 노드, 브랜치, 오픈 진행 링(선택 대기), 노드 이름·배지 색상을 실시간 전환할 수 있다.
  - 내장 프리셋 **`Classic (클래식)`**, **`Vivid (선명)`**, 노드마다 서로 다른 고유 색상을 배정하는 **`Rainbow (다채로운)`** 8색 팔레트, 그리고 6개 색상 항목과 다크/라이트 분할 미리보기를 제공하는 **`Custom (사용자 지정)`** 다이얼로그를 추가했다(선택 상태 및 Custom 색상은 `mouse_moon_state.json`에 자동 저장).
  - `shortcuts.json`과 동일한 방식으로 실행 폴더(또는 `%AppData%\MouseMoon\`)의 외부 `themes.json`으로 테마 프리셋을 자유롭게 확장할 수 있다(`High Contrast (고대비)`, `Pastel (파스텔)` 기본 포함).
- **가려진 거점 노드 자동 숨김 (Occlusion)**:
  - 앱 창 또는 바탕화면의 거점 노드가 다른 상위 창에 가려지면 화면 HUD에서 자동으로 숨기며, 상위 창에서 해당 위치를 클릭·호버해도 숨겨진 노드가 반응하지 않도록 실시간 클릭 재검증과 Z-Order 상하 판별을 적용했다(`WARP TARGETS` 목록 및 `MACROS` 텔레포트는 기존처럼 유지).
- **거점 노드와 겹친 버튼 클릭 개선**:
  - 핀 클릭·호버 히트 반경을 실제 핀 헤드 시각적 크기(`15px`)로 축소해 바늘 끝(앵커)의 버튼 클릭이 가로채지지 않게 했으며, 핀 헤드 위에서도 드래그(`5px` 초과 이동)가 아닌 단순 클릭은 아래 버튼으로 그대로 전달되도록 개선했다.
- **타이핑 중 포그라운드 창 거점 노드 자동 숨김**:
  - 채팅창·편집기 등에서 일반 키보드 입력이 시작되면 현재 타이핑 중인 포그라운드 창의 거점 노드만 일시 완전 숨김 처리해 입력 중인 글자가 가려지지 않게 했으며, 마우스 `90px` 이동·`1.5초` 타이핑 중단·창 전환 시 자동으로 복귀한다(다른 창의 노드는 유지).
- **`.NET 10` 업그레이드**: `mouse_moon`, `mouse_moon_sandbox`, `mouse_moon_tests` 전체 솔루션을 `net10.0-windows10.0.19041.0`으로 업그레이드했다.

### v2.2.2

- **`Satellite: OFF` 원거리 자기 거점 복귀 지원**: `Satellite`가 `OFF`인 상태에서 커서(팝업 기준점)가 자신의 거점 노드로부터 일정 거리(`120px`) 밖에 있을 때 `WARP TARGETS` 목록에 자기 노드도 포함되도록 추가했고, 선택 시 거점 앵커 위치로 바로 복귀할 수 있도록 개선했다.

### v2.2.1

- **노드 핀 드래그 이동 버그 수정**: `WH_MOUSE_LL` 저수준 훅이 `WM_LBUTTONDOWN`을 삼킨 상태에서는 Windows `GetAsyncKeyState(VK_LBUTTON)` 상태가 갱신되지 않아 `WM_MOUSEMOVE`에서 드래그가 즉시 취소되던 문제를 수정했다.

### v2.2.0

- **`Template ID` / `Instance ID (#1, #2)` 아키텍처 분리**:
  - 영구 설계도(`node_template_t`, 고정 `template_id`)와 실행 중인 창별 노드(`regional_node_t`, 고유 `instance_id`)를 분리했다.
  - Visual Studio 등 동일 앱 창을 2개 이상 실행하면 저장된 Template 위치로 각 창에 Instance가 자동 생성되며, 창이 2개 이상 열려 있을 때만 `#1`, `#2` 접미사를 표시한다(1개일 때는 번호 생략).
  - 창 종료 시 마지막으로 닫힌 창의 최종 상대 위치를 Template에 기억해, 두 창을 종료 후 다시 실행해도 노드가 중복 누적되지 않고 마지막 1세트만 깔끔하게 복원된다. 떼어낸 문서 탭 등 `SUB_WINDOW` 노드는 창 종료 시 자동 삭제되며 매크로에 연결된 서브 다이얼로그만 `Title` 템플릿으로 자동 보존된다.
  - 다중 창이 열려 있을 때 팝업의 `MACROS` 항목도 `▶ 매크로명 #1`, `▶ 매크로명 #2`로 구분 표시되어 Chrome 등 다른 앱에서도 무지개 리플로 대상 창을 확인하고 정확히 실행할 수 있다.
- **저장 옵션 제거 및 기본 자동 저장 + Auto Test 프로필 분리**:
  - 팝업 메뉴의 `Node: Temp / Perm` 전환과 트레이의 수동 `Save Profile`을 제거하고, 노드·매크로 변경 및 창 종료 시 기본 프로필(`mouse_moon_profile.json`)에 원자적 자동 저장되도록 단순화했다.
  - 트레이 메뉴의 Auto Test 섹션(`MCP Server: ON/OFF` 아래)을 **`Export Test Profile...`**, **`Load Test Profile...`** 로 정리했고, `MCP Server: OFF`로 Auto Test를 종료하면 로드된 테스트 프로필에서 기본 프로필로 자동 복귀하도록 구현했다(API 동적 노드 및 테스트 프로필은 기본 프로필을 오염시키지 않도록 완전 격리).
- **팝업 메뉴 `SYSTEM SETTINGS` 접기/펼치기 UI**: 기본 상태에서 `▸ SYSTEM SETTINGS`로 접혀 팝업 크기를 최소화하고, 클릭·`Enter` 또는 `←`/`→` 키로 팝업을 닫지 않고 즉시 펼치거나 접을 수 있도록 개선했다.

### v2.1.2

- **노드 미연결 매크로 신규 삽입 모드**: 특정 노드에서 `Macro mgmt`를 열었을 때 해당 노드에 연결된 매크로가 없으면 기존 첫 번째 매크로를 덮어쓰지 않고 신규 매크로 삽입 상태로 바로 시작하도록 개선했다(기존 매크로만 편집할 때 미사용 빈 초안은 자동 정리).
- **팝업 메뉴 매크로 이름순 정렬**: 팝업 메뉴의 `MACROS` 목록과 `Macro mgmt` 콤보박스에서 매크로가 이름순(대소문자 무시)으로 정렬되어 표시되도록 변경했다.
- **전체 노드 Show/Hide 토글**: 팝업 메뉴 `SYSTEM SETTINGS`에 `Nodes: Show / Hide` 항목을 추가해 화면의 모든 지역 노드 핀을 일괄 숨김/표시할 수 있게 했다(숨김 중 새 노드 생성 시 자동 표시, `←`/`→` 실시간 전환 지원).
- **Free Branch Node 제공**: 거점 노드가 없는 창·바탕화면(또는 `Nodes: Hide` 상태)에서도 커서를 대각선 오프셋으로 추종하는 독립 **Free Branch** 노드(하늘색 링)와 `Free Branch: ON / OFF` 토글을 추가했다(타이핑 시 자동 숨김·90px 이동 시 재활성화, 작업표시줄 회피).
- **간헐적 클릭 잠김(커서 클릭 불가) 현상 수정**: `WM_LBUTTONUP` 누락으로 `my_dragged_node`가 고착되던 상태의 자동 복구(`VK_LBUTTON` 상태 재검증), 비가시/만료 팝업 메뉴 불변식 정리, 팝업 메뉴와 핀 사이 투명 브리지 영역(`mp_bridge_rect_px`)의 클릭 삼킴 방지 및 메뉴 바깥 클릭 시 즉시 닫힘·클릭 통과 처리를 적용했다.

### v2.1.1

- **멀티 창·듀얼 모니터 `Perm (App)` 노드 고정 개선**: Visual Studio의 떼어낸 문서 탭 등 동일 앱의 여러 창이 동시에 열려 있을 때 다른 창을 클릭해도 `Perm (App)` 노드가 임의로 옮겨가지 않고 원래 바인딩된 창에 고정되도록 개선했다(창이 닫혀 `DORMANT` 상태가 되었을 때만 새 창에 자동 복원).
- **편집 중 브랜치 노드 충돌 및 팝업 오발 방지**:
  - 일반 키보드 타이핑 시 브랜치 노드가 거점 노드로 부드럽게 귀환하고, 커서가 `90px` 이상 이동할 때만 재추종하도록 구현해 코딩·문서 편집 중 짧은 수정 클릭 시 충돌을 막았다.
  - 브랜치 추종 위치를 커서 정중앙 일직선 대신 대각선 바깥(`+46, +42px`, 창 우측·하단 경계에서는 반대 대각선 자동 반사)으로 변경하고, 커서가 브랜치로 의도적 접근 시 제자리에 고정하며 이동 중 호버 오픈을 차단했다.

### v2.1.0

> **안내**: 본 v2.1.0은 내장 MCP 서버, Python 고속 자동 테스트 러너(`ai_client/python_runner`), 공개 데모 타깃 앱(`mouse_moon_sandbox`)을 포함한 **테스트용 프리뷰 버전**입니다.  
> **Macro(매크로)** 및 **MCP/자동 테스트** 기능은 프리뷰 기간(`2029.12.31`까지) 동안 제공되며, 만료 후에도 `Quick Warp`와 해당 기능은 안내 메시지와 함께 계속 사용하실 수 있습니다.

- `ai_client/python_runner` Python 고속 자동 테스트 SDK(`mouse_moon_client.py`, `oracle.py`, `report.py`)를 추가했다. AI 클라이언트가 Python 테스트 스크립트를 작성·실행하고, **Tier 1(결정적 센서·Diff·클립보드) → Tier 2(Pillow 로컬 ROI 색상·골든 이미지 유사도) → Tier 3(선택적 Gemini VLM API 또는 `NEEDS_AI_REVIEW` 증적 번들)** 계층형 오라클로 판정하며, `GEMINI_API_KEY`는 저장소 외부(환경변수 또는 `%LocalAppData%\MouseMoon\ai_oracle.json`)로 안전하게 격리했다.
- 외부에서도 기밀 소프트웨어 없이 MCP 자동 테스트를 바로 체험할 수 있는 독립 WPF 데모 앱 **`mouse_moon_sandbox`** 소스를 공개했다(좌/더블/우클릭, 키보드·클립보드, 30항목 스크롤 `ComboBox`/`ListBox`, 모달·모덜리스 서브 창, 3초/6초 `IsHungAppWindow` 프리징 시뮬레이션, 인터랙티브 ROI 드래그 캔버스, 실시간 이벤트 로그).
- `observe_window`(및 `capture_options`)에 **`bring_to_front`** 옵션을 추가해 다른 창 뒤에 가려진 대상 창도 별도 우회 클릭 없이 전면 활성화 후 깨끗하게 캡처하도록 개선했다.
- `new_windows` 및 신규 다이얼로그 감지에 시스템·보조 창(`SysShadow`, `tooltips_class32`, `IME`, `MSCTFIME UI`, `CiceroUIWndFrame` 등) 공통 필터를 적용했고, 닫힌 창 HWND로 `create_node`가 호출될 때 디버거 중단 없이 `[WARN]` 로그 기록 및 구조화 오류(`isError: true`)를 반환하도록 안정화했다.
- [ai_client/README.md](./ai_client/README.md)에 기존 자동화 툴 vs AI Client 단독 vs `AI Client + Python + Mouse Moon` 3자 비교표, Python 테스트 스크립트 생성 프롬프트 예시, `mouse_moon_sandbox` 실행 가이드를 정리했다.

### v2.0.1

> **안내**: 본 v2.0.1은 내장 MCP 서버 및 AI 자동 테스트 연동을 포함한 **테스트용 프리뷰 버전**입니다.  
> **Macro(매크로)** 및 **MCP/자동 테스트** 기능은 프리뷰 기간(`2029.12.31`까지) 동안 제공되며, 만료 후에도 `Quick Warp`와 해당 기능은 안내 메시지와 함께 계속 사용하실 수 있습니다.

- 내장 로컬 Streamable HTTP MCP 서버(`127.0.0.1`, 기본 포트 `47891`, 기본 `OFF`, Bearer 토큰 인증 및 `Origin`/`Host` 헤더 차단)와 트레이 `MCP Server: ON/OFF` 토글, CLI 실행 인자(`--mcp`, `--mcp-port`, `--mcp-token`, `--mcp-ephemeral-token`, `--no-tray`)를 추가했다.
- AI 클라이언트 자동 테스트 연동을 위한 24종 MCP Tool을 구현했다(상태·프로필·창/노드/매크로 조회, API 동적 노드 생성·삭제·세션 격리 정리, 옵션형 화면 캡처·전/후 픽셀 `diff`·`IsHungAppWindow` 프리징/프로세스 생존 관측, 클립보드 조회).
- 세션 기반 단일 스텝 실행(`session_step_next`)과 체크포인트 연속 실행(`session_run_to_checkpoint`, 스텝별 `checkpoint` 저장) 및 내부 진행 단계(`BEFORE_ACTION`/`DURING_ACTION`/`AFTER_ACTION_WAIT`) 추적을 추가했다.
- 자동 테스트 실행 중 사용자가 트랙볼/마우스(데드존 적용) 또는 키보드를 입력하면 즉시 일시정지해 입력을 양보하고, AI 클라이언트가 보낸 4색 추천 배지(`Retry Step` / `Next Step` / `Restart Case` / `Abort Case`)를 상단 중앙에 고정 표시해 `Ctrl + Shift + R` 또는 배지 클릭으로 안전하게 재개하도록 구현했다.
- 매크로 스텝의 사용자 입력 대기 시 AI 클라이언트가 화면 상단에 멀티라인 안내 메시지를 표시하고 스텝 완료 시 자동 숨김 처리하는 `show_hud_message` 기능과, 클라이언트 연동 자료(`ai_client/mcp_client_config.example.json`, `ai_client/SKILL.md`)를 추가했다.
- 비동기 파일 로거(실행 폴더 `logs\` 우선·`%LocalAppData%\MouseMoon\logs\` 폴백, 5 MB 롤링, 7일 자동 정리)와 트레이 `Debug Log: ON/OFF` 토글을 추가했다.
- 일반 권한에서 관리자 권한 창에 노드를 생성할 때 Windows UIPI 차단 가능성을 알리고 바로 `Restart as Admin`을 실행할 수 있는 안내창을 추가했으며, 드래그·트레이 메뉴 훅 상태 동기화 및 불필요한 메뉴 토스트 제거 등 안정성을 개선했다.
- `Macro` 및 `MCP/자동 테스트` 프리뷰 기간(`~2029.12.31`) 소프트 안내 모듈을 추가했다.

### v1.1.2 

- `Ctrl + Shift + M`으로 팝업을 열 때 커서가 노드 위에 선택되지 않은 상태라면 단일 노드라도 `WARP TARGETS`에 표시되도록 수정했다.
- MS Word 등 타 앱 위에서 `Rename Node`와 `Macro mgmt` 창을 열 때 키보드 포커스가 팝업 창으로 확실히 넘어오도록 보강했다.
- 매크로 스텝의 `Wait For`에 인터랙티브 대기 5종(`Dialog Close`, `Click (L/R)`, `Left Click`, `Enter Key`, `Drag Drop (Selection)`)과 커서 옆 대기 상태 HUD 배지를 추가했다.
- 매크로 복귀 시 출발 창이 겹친 다른 창 아래에 있으면 최상단으로 활성화하도록 개선했고, 지역 노드나 브랜치 노드를 직접 클릭하면 해당 창을 활성화하고 노드 위치로 이동하도록 추가했다.
- 팝업 메뉴에 3단계 영구/임시 노드 전환(`Temp` / `Perm (App)` / `Perm (Title)`)을 추가하고, 트레이 메뉴의 프로필 저장/열기(`Save Profile`, `Save Profile As...`, `Load Profile...`) 및 시작 시 마지막 프로필 자동 복원을 구현했다.
- 팝업 메뉴의 설정 항목 위에 마우스를 호버한 상태에서도 `←`/`→` 키로 값(`Node`, `Resp. Time`, `Satellite`, `Ghost Line`)을 즉시 변경할 수 있도록 개선했다.
- 영구 노드의 창이 닫혀도 `DORMANT`(대기) 상태로 유지해 앱 재실행(MS Word 등)이나 독립 서브 창 출현 시 DPI 100% 모서리 앵커 기준으로 자동 복원되도록 했으며, 미실행 메인 창 매크로는 비활성화하고 예약된 서브 창(`Sub · Standby`) 스텝은 창 출현 대기 후 자동 바인딩 실행하도록 연동했다.

### v1.1.1

- 노드 생성 방식을 `Ctrl + Shift + 좌클릭`으로 변경하고 윈도우당 1개 노드 제한을 해제했으며, `Create Node`와 `Allow Creation` 메뉴를 제거했다.
- 키보드 팝업 제어(`Ctrl + Shift + M` 표시, `↑`/`↓` 선택, `←`/`→` 값 변경, `Enter` 실행, `ESC` 해제)를 추가했다.
- 연결된 노드가 없는 창에서 `Ctrl + Shift + M`으로 팝업을 열 때도 표시되도록 하고 `Delete Node` 등 노드 전용 항목을 비활성화했으며, `Ghost Line` 기본값을 `OFF`로 변경했다.
- 관리자 권한 앱 위에서도 동작하도록 트레이 메뉴에 `Restart as Admin`(승격 실행 시 `Running as Admin` 표시)과 안전한 뮤텍스 인수인계를 추가했다.

### v1.1.0

- `SYSTEM SETTINGS` 첫 항목에 `Macro mgmt`를 추가해 이름 있는 매크로를 생성·삭제(`New`/`Delete`)하고, 마우스(`Left/Double/Right Click`, `Move Only`)와 키보드(`Key Combo`) 제스처를 복수 스텝으로 조합할 수 있게 했다.
- `Steps` 목록은 빈칸 클릭으로 스텝을 추가하고 선택 항목 위의 플로팅 버튼(`▲`/`▼`/`✕`)으로 이동·삭제하도록 구성했으며, 여러 앱의 노드를 하나의 매크로 체인으로 연결할 수 있게 했다.
- 팝업 메뉴의 `MACROS` 섹션에서 호버로 대상 노드와 경로(`1 → 2 → 3`)를 미리 보고 좌클릭으로 실행하며, 실행 중 `ESC` 키로 즉시 중단하도록 구현했다.
- 매크로 완료 후 복귀 정책(`Smart Return`/`Stay`/`Always Return`)을 추가해 MFC 창·프린트 창 등 새 다이얼로그가 감지되면 중앙으로 이동하고, 없으면 기존 창과 작업 위치로 복귀하도록 했다.
- 대상 노드의 앱을 자동 감지해 `Key Combo` 단축키 프리셋을 제안하도록 추가했고, 필수 공용 단축키만 내장한 채 주요 앱 단축키는 실행 파일 옆의 `shortcuts.json`에서 로드하도록 분리했다.
- 마우스 버튼 누름 중 팝업 오픈을 차단하고, 브랜치 히트 반경 축소·커서 속도 필터·진입 체류 시간 및 원형 로딩 링을 적용해 커서를 빠르게 지나칠 때의 팝업 오발을 줄였다.

### v1.0.1

- 시스템 트레이 상주(좌클릭 ON/OFF 토글, 우클릭 메뉴)와 Windows 자동 실행, 단일 인스턴스 실행 보장을 추가했다.
- 작업표시줄과 Alt+Tab에서 오버레이 창을 숨기고, 작업표시줄·트레이 영역 클릭 시 노드가 생성되지 않도록 막았다.
- 팝업 메뉴의 렌더링과 마우스 히트 테스트를 단일 레이아웃으로 통합하고, 화면 경계 클램핑과 항목 호버 하이라이트를 적용했다.
- 창 노드 팝업에서 바탕화면 노드로 이동하지 않던 문제를 수정하고, `WARP TARGETS` 항목 직접 클릭 시 즉시 이동하도록 개선했다.
- `Resp. Time` 설정을 실제 반응 시간(Low/Medium/High)에 연동하고, `Create Node`, `Rename Node`, 최소화 표시 `(_)` 및 DPI·멀티모니터 좌표 동기화 버그를 수정했다.
- HUD 렌더링을 `DrawingVisual` 방식으로 전환하고, `Rename Node` 다이얼로그를 훅 콜백에서 비동기 분리해 안정성과 성능을 개선했다.

---

## 라이선스

- **개인 및 비영리 기관**: 무료 (비상업적 개인 사용, 교육·연구·비영리 목적)
- **영리 기관 (기업·법인 등)**: 유료 (상업적 업무 환경에서의 사용 및 사내 배포 시 별도 상업용 라이선스 필요)
- **프리뷰 기능 안내 (`Macro` / `MCP·자동 테스트`)**: 프리뷰 기간(`2029.12.31`까지) 동안 제공되며, 만료 후에도 `Quick Warp`와 해당 기능은 안내 메시지와 함께 계속 사용할 수 있습니다.

영리 기관 도입, 상업용 라이선스 및 맞춤 기능 문의는 아래 이메일로 연락해 주세요.  
무단 재배포 및 상업적 재판매는 금지됩니다.

---

## 특허

대한민국 특허 출원 중

---

## 문의

sanglim.lee@hotmail.com

---

## Overview

**Mouse Moon** is a Windows utility that provides a **Quick Warp (Teleport)** feature for instantly moving the mouse cursor to frequently accessed locations.

When the user presses `Ctrl + Shift + Left Click` on the desktop or any window, Mouse Moon creates a **Regional Node** at that location.

Each Regional Node owns a **Branch Node**.

Inside an active window, the Branch Node follows the current cursor position. For desktop nodes, the Branch Node remains fixed at its designated position.

Users can freely drag and reposition nodes. When the cursor hovers over a Node or Branch Node, a popup menu appears, allowing quick access to navigation and configuration functions.

### Practical Use Cases

1. **Skip YouTube Ads While Editing in MS Word**: When a YouTube ad starts playing while you are working in MS Word, trigger a macro to close or skip the ad and immediately return to your MS Word document to resume editing without losing focus.
2. **Insert & Style Captions in MS Word Automatically**: While editing in MS Word, run a macro to insert a caption, switch it to your preferred caption style, and immediately continue writing without repetitive manual clicks.

---

## Features

- Quick Warp (Cursor Teleportation & Direct Node Click Window Activation)
- Node Macro (Multi-step mouse/keyboard macros with interactive `Wait For` pauses and smart dialog detection/return)
- Permanent node profiles (Save/Load & automatic restoration for relaunched apps and scheduled sub-windows)
- HUD Theme System (tray right-click `Theme`: built-in `Classic`, `Vivid`, per-node multi-color `Rainbow`, interactive `Custom` color dialog, and external `themes.json` presets)
- Built-in local MCP server for AI-assisted auto-testing (step/checkpoint sessions, user-interrupt pause/resume, optional visual observation, Python fast runner & Tier 1~3 tiered oracle) *(v2.3.1 Test Preview)*
- Asynchronous diagnostic file logging (5 MB rolling, 7-day retention), system tray residence, keyboard popup control, and Windows auto-start

---

## Basic Usage

### 1. Create a Node

Press `Ctrl + Shift + Left Click` on the desktop or any window to create a node at the cursor location. Multiple nodes can be freely created in the same window.

### 2. Move a Node

Nodes can be repositioned by dragging them.

### 3. Open the Popup Menu

Pause the cursor over a Node or Branch Node, or press `Ctrl + Shift + M` to display the popup menu.

### 4. Menu Structure

The popup menu consists of the following sections:

- WARP TARGETS (Node List)
- MACROS (shown when macros are registered)
- SYSTEM SETTINGS

---

## Node List

Hover over a node item in WARP TARGETS for the configured response time, or left-click (or press `Enter`) to instantly teleport the cursor to the selected node.

---

## Settings Menu

### Macro mgmt

Creates, edits, and deletes named macros combining multiple mouse and keyboard steps (including app-specific `shortcuts.json` presets), interactive `Wait For` triggers (`Dialog Close`, `Click (L/R)`, `Left Click`, `Enter Key`, `Drag Drop (Selection)`), and standby sub-window nodes.

### Delete Node

Deletes the selected node. (Disabled when opening the popup via `Ctrl + Shift + M` with no bound node.)

### Rename Node

Renames the selected node.

### Delete All Nodes

Deletes all nodes.

### Resp. Time

Configures the dwell delay (`Low` / `Medium` / `High`) before Quick Warp is activated.

### Satellite

Configures the destination of Quick Warp.

- ON: Teleport to the Branch Node (last cursor) position.
- OFF: Teleport to the Regional Node's original position.

### Nodes (Show / Hide)

Globally shows or hides all regional node pins on screen (default: `Show`). While hidden, `WARP TARGETS`, `MACROS`, and toggling `Nodes: Show` remain accessible via `Free Branch` or `Ctrl + Shift + M`.

### Ghost Line

Shows or hides the connection line between a Regional Node and its Branch Node (default: `OFF`).

### Free Branch

Enables or disables the standalone **Free Branch** trailing node (sky-cyan ring) in windows or desktops without a bound regional node—or while `Nodes: Hide` is active (default: `ON`). Hovering opens the detached popup menu directly.

### Exit

Closes Mouse Moon.

---

## Keyboard Shortcuts

- `Ctrl + Shift + Q`: Enable / disable Quick Warp
- `Ctrl + Shift + Left Click`: Create a regional node at cursor
- `Ctrl + Shift + M`: Open popup menu at current cursor
- `Ctrl + Shift + R`: Approve AI-recommended resume when auto-test is paused by user input
- `Up` / `Down` in popup: Navigate menu items
- `Left` / `Right` in popup: Adjust setting values (`Resp. Time`, `Satellite`, `Nodes`, `Ghost Line`, `Free Branch`)
- `Enter` / `ESC` in popup: Execute selected item / close popup (`ESC` also cancels a running macro)

Note:

To completely exit the application, select **Exit** from the popup menu or the system tray icon's right-click menu. Main-window and desktop nodes auto-save to the default profile (`mouse_moon_profile.json`). For automated testing, use **Export Test Profile...** and **Load Test Profile...** under the **MCP Server** section in the tray menu (turning **MCP Server** OFF automatically restores your default profile). To interact with elevated (Administrator) applications, select **Restart as Admin** from the system tray menu. Toggle verbose diagnostics via **Debug Log** and the built-in local MCP endpoint via **MCP Server**.

---

## Release Notes

### v2.3.1 (Latest)

- **Automatic HUD Overlay `Topmost` Z-Order Recovery**: Fixed an issue where YouTube fullscreen transitions, browsers, or Windows shell events could demote the transparent HUD overlay behind regular application windows—making newly created and existing regional nodes invisible until tray right-click restored it. Added `overlay_z_order_guard_t` checks in the 50ms window sync loop as well as right after node creation and teleportation to restore `HWND_TOPMOST` via `SetWindowPos(..., SWP_NOACTIVATE)` without stealing focus (while skipping shell UI, own modals/tray menus, and rate-limiting repeated retries).
- **Enhanced Overlay & Occlusion Diagnostic Logging**: Logged `[WARN]` entries (`overlay_topmost_restored`) whenever Topmost recovery triggers, and added `[DEBUG]` logs (`node_Sync_occlusion_state_`) recording the covering window handle and class name when `Debug Log: ON` is enabled.
- **`Alt + PrintScreen` Shortcut Capture & Common Presets**: Added `PreviewKeyUp` handling in `Macro mgmt` so `Print Screen` / `Alt + PrintScreen` (which Windows delivers on key-up only) can be recorded directly, plus built-in Common presets for `Capture Window (Alt + PrintScreen)` and `Capture Screen (PrintScreen)`.
- **Macro `After Macro: Stay` Final Position Alignment**: Ensured `Stay` moves and syncs the cursor to the macro's final step destination even after same-window `Key Combo` steps or interactive waits.
- **Popup Menu `Clear Window Nodes`**: Added `Clear Window Nodes` right above `Delete All Nodes` in `SYSTEM SETTINGS` to delete all nodes belonging to the selected node's window (or desktop) in one step.
- **Refreshed System Tray Icon**: Replaced the top-right arrow logo with a top-left mouse cursor accompanied by a small trailing branch dot at its tail.

### v2.3.0

- **HUD Theme System (`Theme`)**:
  - Added a `Theme` submenu to the system tray right-click menu to customize regional node pins, branches, open progress rings, and node label badges at runtime.
  - Included built-in presets **`Classic`**, **`Vivid`**, per-node 8-color **`Rainbow`**, and an interactive **`Custom`** color dialog with 6 configurable color slots and a split Dark/Light live preview (persisted atomically in `mouse_moon_state.json`).
  - Added external `themes.json` preset loading next to the executable (or in `%AppData%\MouseMoon\`, matching `shortcuts.json`) with default `High Contrast` and `Pastel` presets.
- **Automatic Hiding of Occluded Regional Nodes**:
  - Automatically hides app and desktop regional nodes from the HUD whenever another window covers their anchor or pin head, and blocks mouse clicks/hovers on upper windows from hitting hidden nodes via live click-time occlusion revalidation and Z-order comparison (while keeping them available in `WARP TARGETS` and `MACROS`).
- **Button Click Pass-Through Under Regional Nodes**:
  - Tightened pin click/hover hit radius to match the exact visual pin head radius (`15px`) so buttons at the needle anchor (`20px` below) receive clicks natively without interference, and replayed simple clicks (movement `<= 5px`) on the pin head through to underlying buttons while reserving `> 5px` movement for pin dragging.
- **Auto-Hide Foreground Nodes While Typing**:
  - Automatically hides regional nodes belonging to the active foreground window during keyboard typing so text inputs (e.g., chat prompts, editors) are never obstructed, automatically restoring them on `90px` mouse movement, `1.5s` typing idle, or window switch (leaving nodes on other windows visible).
- **`.NET 10` Upgrade**: Upgraded `mouse_moon`, `mouse_moon_sandbox`, and `mouse_moon_tests` to `net10.0-windows10.0.19041.0`.

### v2.2.2

- **Self-Node Return Target When `Satellite: OFF`**: Included the owning regional node in `WARP TARGETS` (and enabled self-warp back to its anchor) whenever `Satellite` is `OFF` and the popup opens beyond `120px` from the regional node anchor.

### v2.2.1

- **Fixed Node Pin Drag Cancellation**: Removed the `GetAsyncKeyState(VK_LBUTTON)` check inside `WM_MOUSEMOVE` during active pin drags, which falsely cancelled drags immediately because Windows does not update the async key state for `WM_LBUTTONDOWN` events swallowed by `WH_MOUSE_LL`.

### v2.2.0

- **`Template ID` / `Instance ID (#1, #2)` Architecture**:
  - Separated persistent node blueprints (`node_template_t`, fixed `template_id`) from live per-window runtime nodes (`regional_node_t`, unique `instance_id`).
  - Launching multiple windows of the same app (e.g., two Visual Studio windows) automatically spawns instances from the remembered Template on each window and displays `#1`, `#2` badges only when 2+ windows are open (omitted when only 1 window is open).
  - Closing a window commits its final relative node positions to the Template (last-window-wins), preventing duplicate node pile-ups on relaunch; detached sub-windows (`SUB_WINDOW`) remain ephemeral on close unless promoted to a `Title` Template by a macro.
  - Multi-instance macros automatically expand as `▶ Macro #1`, `▶ Macro #2` in the popup menu so users can visually confirm the target window via the rainbow ripple and execute directly even from another app such as Chrome.
- **Simplified Auto-Save & Auto Test Profile Isolation**:
  - Removed the `Node: Temp / Perm` popup toggle and manual tray `Save Profile` item—nodes and macros now auto-save atomically to `mouse_moon_profile.json` by default.
  - Grouped **`Export Test Profile...`** and **`Load Test Profile...`** under the tray's `MCP Server` Auto Test section, automatically restoring the default user profile when `MCP Server` is turned OFF (while keeping API dynamic nodes and test profiles strictly isolated from auto-save).
- **Collapsible `SYSTEM SETTINGS` in Popup Menu**: Collapsed `SYSTEM SETTINGS` to a compact `▸ SYSTEM SETTINGS` header row by default and allowed toggling expand/collapse in-place via click, `Enter`, or `Left`/`Right` arrow keys without closing the popup.

### v2.1.2

- **Macro Dialog Insert Mode for Unlinked Nodes**: Opening `Macro mgmt` from a node with no linked macro now starts with a fresh new macro draft instead of auto-selecting the first existing macro, preventing accidental overwrites (unused empty drafts are cleaned up automatically if switching to edit another macro).
- **Alphabetical Macro Sorting**: Sorted macros alphabetically (case-insensitive) in both the popup menu's `MACROS` section and the `Macro mgmt` macro selector.
- **Global Nodes Show/Hide Toggle**: Added `Nodes: Show / Hide` to `SYSTEM SETTINGS` (with click, `Enter`, and live `Left`/`Right` key toggling) to hide or show all regional pins on demand while keeping `WARP TARGETS` and `MACROS` accessible.
- **Free Branch Node**: Added a standalone **Free Branch** trailing dot (sky-cyan ring) and `Free Branch: ON / OFF` toggle so users can open the popup menu even in windows or desktops without any regional node (or while nodes are hidden), complete with diagonal trailing, approach freeze, typing auto-hide with 90px wake-up, and taskbar avoidance.
- **Intermittent Click-Lock Fix**: Added automatic recovery when a missed `WM_LBUTTONUP` leaves pin drag state (`my_dragged_node`) stuck, enforced open-menu visibility invariants so hidden/stale menus cannot swallow clicks, restricted popup click capture strictly to `mp_panel_rect_px` (excluding the invisible hover bridge `mp_bridge_rect_px`), and ensured clicking outside an open popup always closes it and passes the click through.

### v2.1.1

- **Multi-Window & Dual-Monitor `Perm (App)` Node Pinning**: Prevented `Perm (App)` nodes from jumping to another window of the same app (e.g., Visual Studio main window vs. detached floating document tabs across dual monitors) when switching focus; nodes now stay anchored to their bound window while it remains open and only rebind when transitioning from `DORMANT`.
- **Editor-Friendly Branch Trailing & Popup Anti-Collision**:
  - Retreated the branch node smoothly back to its regional pin during normal typing and only resumed cursor following once the cursor moves `90px` or more, eliminating accidental triggers during quick editing clicks.
  - Switched branch trailing from collinear pursuit to a diagonal offset (`+46, +42px`, auto-reflecting at right/bottom window edges), froze the branch in place during intentional cursor approach, and suppressed hover-open while the branch is in flight.

### v2.1.0

> **Note**: v2.1.0 is a **test preview release** introducing the Python fast auto-test runner (`ai_client/python_runner`) with a Tier 1–3 oracle and the open-source WPF target demo app (`mouse_moon_sandbox`).  
> **Macro** and **MCP/Auto-Test** are provided under a preview period through `2029.12.31` (after expiration, `Quick Warp` and these features remain available with a soft notice).

- Added the `ai_client/python_runner` Python auto-test SDK (`mouse_moon_client.py`, `oracle.py`, `report.py`) so AI clients can author and run fast deterministic Python test scripts with a **3-tier oracle** (**Tier 1** deterministic sensors/diff/clipboard → **Tier 2** local Pillow ROI color & golden-image similarity → **Tier 3** selective Gemini VLM API or `NEEDS_AI_REVIEW` evidence bundle), atomic JSON/Markdown reporting, and repository-isolated `GEMINI_API_KEY` loading (environment variable or `%LocalAppData%\MouseMoon\ai_oracle.json`).
- Published the standalone WPF demo target app **`mouse_moon_sandbox`** source for immediate hands-on MCP auto-testing (Left/Double/Right clicks, keyboard/clipboard state oracle, 30-item scrollable `ComboBox`/`ListBox`, modal & modeless sub-windows, 3s/6s `IsHungAppWindow` freeze simulation, interactive ROI drag canvas, and live event log).
- Added the `bring_to_front` option to `observe_window` (and `capture_options`) so occluded windows are activated and repainted cleanly before `BitBlt` capture without extra workaround steps.
- Applied a unified ignored-window-class filter (`SysShadow`, `tooltips_class32`, `IME`, `MSCTFIME UI`, `CiceroUIWndFrame`, etc.) across `new_windows` and dialog detection, and converted closed-HWND `create_node` failures into structured MCP `isError: true` responses with `[WARN]` logging.
- Added [ai_client/README.md](./ai_client/README.md) with a 3-way comparison (Traditional Tools vs. Standalone AI Client vs. `AI Client + Python + Mouse Moon`), ready-to-use Python script generation prompts, and `mouse_moon_sandbox` execution guides.

### v2.0.1 

> **Note**: v2.0.1 is a **test preview release** introducing the built-in MCP server and AI-assisted auto-testing features.  
> **Macro** and **MCP/Auto-Test** are provided under a preview period through `2029.12.31` (after expiration, `Quick Warp` and these features remain available with a soft notice).

- Added a built-in local Streamable HTTP MCP server (`127.0.0.1`, default port `47891`, OFF by default, constant-time Bearer token auth with `Origin`/`Host` blocking), tray **MCP Server: ON/OFF** toggle, and CLI flags (`--mcp`, `--mcp-port`, `--mcp-token`, `--mcp-ephemeral-token`, `--no-tray`).
- Implemented 24 MCP tools for AI-driven automated testing (status/profile/window/node/macro discovery, dynamic API node creation/deletion with session-scoped cleanup, optional screen capture with before/after pixel `diff`, `IsHungAppWindow` freeze/crash health checks, and clipboard reading).
- Added session-based single-step execution (`session_step_next`), continuous checkpoint execution (`session_run_to_checkpoint` with profile `checkpoint` persistence), and step execution phase tracking (`BEFORE_ACTION`/`DURING_ACTION`/`AFTER_ACTION_WAIT`).
- Added real-time user interruption detection (trackball/mouse with deadzone and keyboard input) that immediately yields control and pauses the session, paired with a fixed top-center 4-color AI-recommended resume badge (`Retry Step` / `Next Step` / `Restart Case` / `Abort Case`) operable via `Ctrl + Shift + R` or direct badge click.
- Added `show_hud_message` so AI clients can display multi-line on-screen guidance banners during interactive user-input `Wait For` macro steps (with automatic dismissal upon step completion), along with AI client integration assets (`ai_client/mcp_client_config.example.json`, `ai_client/SKILL.md`).
- Added a non-blocking asynchronous file logger (`logs\` beside the executable with `%LocalAppData%\MouseMoon\logs\` fallback, 5 MB `_1`/`_2` rolling, and 7-day automatic cleanup) with a tray **Debug Log: ON/OFF** toggle.
- Added elevated-window detection when creating nodes from a non-elevated Mouse Moon instance with an optional one-click **Restart as Admin** prompt, improved drag/tray hook state handling, and removed unnecessary menu toasts.
- Added a soft preview expiration notice module (`~2029.12.31`) for **Macro** and **MCP/Auto-Test**.

### v1.1.2 

- Fixed `Ctrl + Shift + M` popup so an unselected single node still appears under `WARP TARGETS`.
- Ensured modal dialogs (`Rename Node` and `Macro mgmt`) reliably acquire foreground keyboard focus when opened over applications such as MS Word.
- Added 5 interactive `Wait For` triggers (`Dialog Close`, `Click (L/R)`, `Left Click`, `Enter Key`, `Drag Drop (Selection)`) to macro steps along with a cursor-adjacent waiting status HUD badge.
- Improved macro return to reliably activate the origin window when occluded behind another overlapping window, and added direct click on a regional or branch node to activate its window and move to the node.
- Added 3-state node persistence toggling (`Temp` / `Perm (App)` / `Perm (Title)`) to the popup menu, atomic JSON profile Save/Load in the system tray (`Save Profile`, `Save Profile As...`, `Load Profile...`), and automatic last-profile restoration on startup.
- Enabled `Left`/`Right` arrow keys to immediately adjust setting values (`Node`, `Resp. Time`, `Satellite`, `Ghost Line`) while hovering an item with the mouse in the popup menu.
- Added `DORMANT` standby lifecycle with DPI-100% edge-anchored coordinate restoration so permanent nodes automatically rebind when apps (such as MS Word) relaunch or independent sub-windows/dialogs open, disabling macros with closed main windows while dynamically waiting and binding scheduled `Sub · Standby` steps during execution.

### v1.1.1

- Changed node creation to `Ctrl + Shift + Left Click`, removed the single-node-per-window restriction, and removed `Create Node` and `Allow Creation` menu items.
- Added keyboard popup navigation (`Ctrl + Shift + M` open, `Up`/`Down` select, `Left`/`Right` change values, `Enter` execute, `ESC` dismiss).
- Allowed opening the popup via `Ctrl + Shift + M` even with no bound node while disabling node-specific actions such as `Delete Node`, and set `Ghost Line` default to `OFF`.
- Added `Restart as Admin` to the system tray menu (showing `Running as Admin` when elevated) with safe single-instance mutex handoff for working over elevated windows.

### v1.1.0

- Added `Macro mgmt` as the first item in `SYSTEM SETTINGS` to create/delete named macros (`New`/`Delete`) and combine multiple mouse (`Left/Double/Right Click`, `Move Only`) and keyboard (`Key Combo`) steps across nodes.
- Designed the `Steps` list with click-empty-area to add steps and floating row buttons (`▲`/`▼`/`✕`) for reordering and deletion.
- Added a `MACROS` section to the popup menu with hover path preview (`1 → 2 → 3`), left-click execution, and immediate `ESC` emergency cancel.
- Added post-macro return policies (`Smart Return`/`Stay`/`Always Return`) with dialog detection (including MFC and classic/modern Print dialogs) to focus detected dialogs or return to the origin cursor position.
- Added automatic target-app shortcut presets for `Key Combo`, keeping only essential common shortcuts built-in while loading app-specific presets from `shortcuts.json` next to the executable.
- Prevented accidental popup triggers while dragging or swiftly passing over branch nodes by blocking hover during mouse button press and adding a reduced hit radius, cursor speed filter, open dwell, and progress ring feedback.

### v1.0.1

- Added system tray residence (left-click ON/OFF toggle, right-click menu), Windows auto-start option, and single-instance enforcement.
- Hid the overlay window from the taskbar and Alt+Tab, and prevented node creation when clicking on the taskbar or system tray.
- Unified popup menu rendering and mouse hit-testing into a single layout with screen-edge clamping and item hover highlighting.
- Fixed an issue where warping from a window node to a desktop node failed, and added immediate warp on clicking a `WARP TARGETS` item.
- Connected `Resp. Time` (Low/Medium/High) to actual dwell delay and fixed bugs in `Create Node`, `Rename Node`, minimized `(_)` display, and DPI/multi-monitor coordinate syncing.
- Switched HUD rendering to `DrawingVisual` and moved the `Rename Node` dialog off the mouse hook callback for better performance and stability.

---

## License

- **Personal & Non-Profit Use**: Free (non-commercial personal use, academic, research, and non-profit organizations)
- **Commercial / For-Profit Organizations**: Paid license required (commercial use and internal enterprise deployment)
- **Preview Notice (`Macro` / `MCP & Auto-Test`)**: Provided under a preview period through `2029.12.31`; after expiration, `Quick Warp` and these features remain available with a soft notice.

For commercial licensing, enterprise adoption, or custom inquiries, please contact **sanglim.lee@hotmail.com**.  
Unauthorized redistribution or commercial resale is prohibited.

---

## Patent

Patent Pending (Republic of Korea)

---

## Contact

sanglim.lee@hotmail.com