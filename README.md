# Mouse Moon

## A node-based cursor teleportation utility for Windows

---

## 스크린 샷

![screen shot](./document/mouse_moon_screenshot.png)

---

# 한국어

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

프로그램 종료는 단축키가 아닌 팝업 메뉴의 **Exit**를 선택해야 합니다.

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

# English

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

To completely exit the application, use **Exit** from the popup menu.

---

## License

Freeware

---

## Patent

Patent Pending (Republic of Korea)

---

## Contact

sanglim.lee@hotmail.com