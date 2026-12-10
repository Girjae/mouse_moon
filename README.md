# Mouse Moon

## A node-based cursor teleportation utility for Windows

---

## 스크린 샷

![screen shot](./document/mouse_moon_screenshot.png)

---

## 소개

**Mouse Moon**은 마우스 커서를 원하는 위치로 빠르게 이동시킬 수 있는 **Quick Warp (Teleport)** 기능을 제공하는 Windows 유틸리티입니다.

사용자가 바탕화면 또는 활성화된 윈도우를 클릭하면 해당 위치에 **Regional Node** (이후 노드)가 생성됩니다.

각 노드는 하나의 **Branch Node** (이후 브랜치 노드)를 가집니다.

활성화된 윈도우 내부에서 브랜치 노드는 현재 마우스 커서를 따라 이동합니다. 반면, 바탕화면에 생성된 노드의 브랜치 노드는 기본 위치에 고정됩니다.

사용자는 노드를 자유롭게 드래그하여 이동시킬 수 있습니다. 또한 커서를 Node 또는 브랜치 노드 위에 위치시키면 팝업 메뉴가 표시되며, 메뉴를 통해 다양한 기능을 사용할 수 있습니다.

---

## 주요 기능

- Quick Warp (마우스 순간 이동)

---

## 사용 방법

### 1. 노드 생성

사용자가 바탕화면 또는 활성화된 윈도우를 클릭하면 해당 위치에 노드가 생성됩니다.

### 2. 노드 이동

생성된 노드는 드래그하여 원하는 위치로 이동할 수 있습니다.

### 3. 메뉴 표시

커서를 Node 또는 브랜치 노드 위에 위치시키면 팝업 메뉴가 표시됩니다.

### 4. 메뉴 구성

팝업 메뉴는 다음 두 개의 영역으로 구성됩니다.

- Node List
- Settings

---

## Node List

Node List의 특정 항목 위에 커서를 일정 시간 동안 위치시키면 커서가 해당 노드 위치로 순간 이동합니다.

---

## Settings

### Create Node

기본적으로 하나의 윈도우에는 하나의 노드만 생성됩니다.

단, 바탕화면에는 여러 개의 노드를 생성할 수 있습니다.

Create Node는 현재 윈도우에 추가 노드를 생성합니다.

### Delete Node

선택된 노드를 삭제합니다.

### Rename Node

선택된 노드의 이름을 변경합니다.

### Delete All Nodes

모든 노드를 삭제합니다.

### Allow Creation

윈도우 클릭 시 노드를 생성할지 여부를 설정합니다.

### Resp. Time

Node List 항목 위에 커서를 위치했을 때 Quick Warp가 실행되기까지의 반응 시간을 설정합니다.

### Satellite

Quick Warp 동작 방식을 설정합니다.

- ON: 브랜치 노드 위치로 이동
- OFF: 노드 기본 위치로 이동

### Ghost Line

노드와 브랜치 노드를 연결하는 선의 표시 여부를 설정합니다.

### Exit

Mouse Moon을 종료합니다.

---

## 단축키

### Quick Warp 활성화/비활성화

```text
Shift + Ctrl + Q
```

참고:

프로그램 종료는 팝업 메뉴 또는 시스템 트레이 아이콘 우클릭 메뉴의 **Exit**를 선택한다.

---

## 변경 이력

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

When the user clicks on the desktop or an active window, Mouse Moon creates a **Regional Node** at that location.

Each Regional Node owns a **Branch Node**.

Inside an active window, the Branch Node follows the current cursor position. For desktop nodes, the Branch Node remains fixed at its designated position.

Users can freely drag and reposition nodes. When the cursor hovers over a Node or Branch Node, a popup menu appears, allowing quick access to navigation and configuration functions.

---

## Features

- Quick Warp (Cursor Teleportation)

---

## Basic Usage

### 1. Create a Node

Click on the desktop or an active window to create a node at the selected location.

### 2. Move a Node

Nodes can be repositioned by dragging them.

### 3. Open the Popup Menu

Hover the cursor over a Node or Branch Node to display the popup menu.

### 4. Menu Structure

The popup menu consists of two sections:

- Node List
- Settings

---

## Node List

Hover over a node item in the Node List. After the configured response time, the cursor is instantly teleported to the selected node.

---

## Settings Menu

### Create Node

By default, each window contains only one node.

Desktop nodes may exist in multiple locations.

Create Node adds an additional node to the current window.

### Delete Node

Deletes the selected node.

### Rename Node

Renames the selected node.

### Delete All Nodes

Deletes all nodes.

### Allow Creation

Enables or disables automatic node creation when clicking within windows.

### Resp. Time

Configures the delay before Quick Warp is activated.

### Satellite

Configures the destination of Quick Warp.

- ON: Teleport to the Branch Node position.
- OFF: Teleport to the Regional Node's original position.

### Ghost Line

Shows or hides the connection line between a Regional Node and its Branch Node.

### Exit

Closes Mouse Moon.

---

## Keyboard Shortcut

### Enable / Disable Quick Warp

```text
Shift + Ctrl + Q
```

Note:

To completely exit the application, select **Exit** from the popup menu or the system tray icon's right-click menu.

---

## Release Notes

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