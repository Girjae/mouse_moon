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

---

## 주요 기능

- Quick Warp (마우스 순간 이동 및 노드 직접 클릭 창 활성화)
- Node Macro (다중 마우스/키보드 스텝, 인터랙티브 `Wait For` 대기 및 스마트 다이얼로그 감지·복귀)
- 영구 노드 프로필 저장/열기, 앱 재실행 및 독립 서브 창 자동 복원(`DORMANT` 동적 바인딩)
- 시스템 트레이 상주, 키보드 팝업 제어 및 Windows 자동 실행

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

### Node (Temp / Perm)

노드의 영구 저장 및 자동 복원 성격을 3단계로 전환한다.

- `Temp`: 임시 노드(창 종료 시 삭제, 프로필 저장 제외)
- `Perm (App)`: 영구 노드·앱 공통(`process + class` 기준, MS Word 등 문서 제목이 바뀌어도 자동 복원)
- `Perm (Title)`: 영구 노드·창 제목 일치(`캡션` 다이얼로그 등 독립 서브 창이나 특정 창에 자동 복원)

### Ghost Line

노드와 브랜치 노드를 연결하는 선의 표시 여부를 설정한다(기본값: `OFF`).

### Exit

Mouse Moon을 종료한다.

---

## 단축키

- `Ctrl + Shift + Q`: Quick Warp 활성화/비활성화
- `Ctrl + Shift + 좌클릭`: 커서 위치에 노드 생성
- `Ctrl + Shift + M`: 현재 커서 위치에 팝업 메뉴 표시
- 팝업 메뉴 내 `↑` / `↓`: 항목 선택 이동
- 팝업 메뉴 내 `←` / `→`: 설정 값 변경 (`Resp. Time`, `Satellite`, `Node`, `Ghost Line`)
- 팝업 메뉴 내 `Enter` / `ESC`: 선택 항목 실행 / 팝업 닫기 (매크로 실행 중 `ESC`는 비상 정지)

참고:

프로그램 종료는 팝업 메뉴 또는 시스템 트레이 아이콘 우클릭 메뉴의 **Exit**를 선택한다. 프로필 저장/열기는 트레이 메뉴의 **Save Profile**, **Save Profile As...**, **Load Profile...** 을 사용하며, 관리자 권한으로 실행된 앱 위에서 사용하려면 **Restart as Admin**을 선택한다.

---

## 변경 이력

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

무료 (Freeware)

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

---

## Features

- Quick Warp (Cursor Teleportation & Direct Node Click Window Activation)
- Node Macro (Multi-step mouse/keyboard macros with interactive `Wait For` pauses and smart dialog detection/return)
- Permanent node profiles (Save/Load & automatic restoration for relaunched apps and scheduled sub-windows)
- System tray residence, keyboard popup control, and Windows auto-start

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

### Node (Temp / Perm)

Cycles a node's persistence and auto-restore behavior across three modes.

- `Temp`: Temporary node (removed when its window closes; excluded from profiles).
- `Perm (App)`: Permanent app-wide node (matches `process + class` regardless of document title, e.g., MS Word main window).
- `Perm (Title)`: Permanent title-matched node (restores on matching independent sub-windows/dialogs or specific titled windows).

### Ghost Line

Shows or hides the connection line between a Regional Node and its Branch Node (default: `OFF`).

### Exit

Closes Mouse Moon.

---

## Keyboard Shortcuts

- `Ctrl + Shift + Q`: Enable / disable Quick Warp
- `Ctrl + Shift + Left Click`: Create a regional node at cursor
- `Ctrl + Shift + M`: Open popup menu at current cursor
- `Up` / `Down` in popup: Navigate menu items
- `Left` / `Right` in popup: Adjust setting values (`Resp. Time`, `Satellite`, `Node`, `Ghost Line`)
- `Enter` / `ESC` in popup: Execute selected item / close popup (`ESC` also cancels a running macro)

Note:

To completely exit the application, select **Exit** from the popup menu or the system tray icon's right-click menu. Use **Save Profile**, **Save Profile As...**, and **Load Profile...** from the tray menu to manage profiles. To interact with elevated (Administrator) applications, select **Restart as Admin** from the system tray menu.

---

## Release Notes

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

Freeware

---

## Patent

Patent Pending (Republic of Korea)

---

## Contact

sanglim.lee@hotmail.com