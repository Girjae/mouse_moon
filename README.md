# Mouse Moon (마우스 문)

> **"원하는 위치로 휙 이동하는 마우스 커서"**

[한국어](#배경) | [English](#mouse-moon-english) · [최신 다운로드](https://github.com/Girjae/mouse_moon/releases/latest) · [공식 제품 페이지](https://girjaesoft.com/product/mouse-moon/)

---

## 스크린 샷

![Mouse Moon 대표 화면](./hero.png)

![Mouse Moon 데모](./demo.gif)

---

## 배경

### 필요성
- 듀얼·와이드 모니터와 여러 앱 창을 오가며 작업할 때, 반복적인 마우스 장거리 이동과 창 전환이 작업 몰입을 끊고 손목 피로를 누적시킵니다.
- MS Word 문서 작성 중 다른 창의 YouTube 광고를 건너뛰거나, 반복적인 캡션 삽입·스타일 변경처럼 **잠깐 다른 위치를 클릭하고 원래 작업 위치로 즉시 돌아와야 하는 흐름**을 기존 단축키나 일반 매크로 도구만으로는 매끄럽게 처리하기 어렵습니다.
- 버튼 위에 떠 있는 오버레이나 타이핑 중인 프롬프트 입력창을 가리는 문제, 창 재실행·다중 창 환경에서 좌표가 어긋나는 문제까지 함께 해결할 실용적인 데스크톱 유틸리티가 필요했습니다.

### 이름의 의미
- **Moon**은 영어로는 달(moon)을, 한글에서는 문(gate)을 의미합니다.
- 지구 주변을 맴도는 달처럼 마우스 커서를 따라다니는 동작과, 문을 통해 다른 공간으로 들어가는 것처럼 원하는 위치로 텔레포트하는 기능을 중의적으로 표현했습니다.

---

## 주요기능

### Quick Warp (순간이동): 호버나 클릭 한 번으로 원하는 창·좌표로 커서 즉시 이동
#### 상세 설명
- 바탕화면이나 임의의 앱 창 위에서 `Ctrl + Shift + 좌클릭`으로 거점 노드(Regional Node)를 자유롭게 배치할 수 있습니다.
- 거점 노드나 커서를 대각선 오프셋으로 추종하는 **Branch Node** / **Free Branch** 위에 커서를 잠시 머물거나 `Ctrl + Shift + M`을 누르면 `WARP TARGETS` 팝업이 열리며, 호버 체류(`Resp. Time`: Low/Medium/High) 또는 클릭/`Enter`로 대상 창 복원·전면 활성화와 함께 커서가 즉시 이동합니다.
- `Satellite` 옵션으로 브랜치의 마지막 작업 위치(`ON`) 또는 거점 앵커 위치(`OFF`, 원거리 자기 거점 복귀 지원) 중 목적지를 선택할 수 있습니다.

### Node Macro (다중 스텝 매크로): 클릭·단축키·사용자 대기·스마트 복귀까지 한 번에 자동화
#### 상세 설명
- 마우스(`Left/Double/Right Click`, `Move Only`)와 키보드(`Key Combo`, `Alt + PrintScreen` 포함 앱별 `shortcuts.json` 프리셋 자동 매칭) 제스처를 여러 창에 걸친 다중 스텝으로 조합할 수 있습니다.
- `Wait For` 인터랙티브 대기 5종(`Dialog Close`, `Click (L/R)`, `Left Click`, `Enter Key`, `Drag Drop (Selection)`)을 지원하며, 완료 후 복귀 정책(`Smart Return` / `Stay` / `Always Return`)으로 새 다이얼로그가 뜨면 중앙으로 이동하고, 없으면 출발 창과 원래 작업 위치로 복귀합니다.
- 매크로 실행 중에는 언제든 `ESC` 키로 즉시 비상 정지할 수 있습니다.

### 영구 프로필 & 다중 창 자동 복원 (`Template` / `Instance`): 창을 닫았다 열어도 노드 자동 복구
#### 상세 설명
- 영구 설계도(`node_template_t`)와 실행 중인 창별 노드(`regional_node_t`)를 분리해, Visual Studio·Edge 등 동일 앱 창을 여러 개 열어도 각 창에 `#1`, `#2` 인스턴스가 자동 투영됩니다.
- 메인 창과 바탕화면 노드는 별도 저장 조작 없이 기본 프로필(`mouse_moon_profile.json`)에 원자적 자동 저장되며, 닫힌 창은 `DORMANT`(대기) 상태로 유지되었다가 재실행 시 DPI 100% 모서리 앵커 기준으로 자동 복원됩니다.

### 방해 없는 지능형 오버레이: 가림 숨김·타이핑 숨김·버튼 클릭 투과·Topmost 자동 복구
#### 상세 설명
- **가려진 노드 자동 숨김(Occlusion)**: 앱 창이나 바탕화면의 거점 노드가 다른 상위 창에 가려지면 화면에서 숨기고 상위 창 클릭·호버에 반응하지 않게 처리합니다(`WARP TARGETS` 텔레포트는 유지).
- **타이핑 중 자동 숨김**: 채팅창·편집기에서 키보드 입력이 시작되면 포그라운드 창의 거점 노드와 브랜치를 숨겨 입력 중인 글자를 가리지 않으며, 마우스 `90px` 이동·`1.5초` 유휴·창 전환 시 자동 복귀합니다.
- **버튼 클릭 투과**: 핀 히트 반경을 실제 핀 헤드 크기(`15px`)에 맞춰 바늘 끝 버튼 클릭을 방해하지 않으며, 핀 헤드 위 단순 클릭(`5px` 이하 이동)도 아래 버튼으로 투명하게 전달합니다.
- **Topmost 자동 복구**: YouTube 전체화면 전환 등 Windows 쉘 이벤트로 오버레이가 뒤로 밀려도 포커스 방해 없이 즉시 최상단 Z-Order를 복구합니다.

### HUD 테마 시스템 (`Theme`): 작업 환경에 맞춘 실시간 노드·브랜치 색상 커스터마이징
#### 상세 설명
- 시스템 트레이 우클릭 메뉴의 `Theme` 서브메뉴에서 **`Classic (클래식)`**, **`Vivid (선명)`**, 노드마다 서로 다른 고유 색상을 배정하는 8색 **`Rainbow (다채로운)`**, 그리고 6개 색상 슬롯과 다크/라이트 분할 미리보기를 제공하는 **`Custom (사용자 지정)`** 다이얼로그를 실시간 전환할 수 있습니다.
- 실행 폴더(또는 `%AppData%\MouseMoon\`)의 외부 `themes.json`으로 커스텀 프리셋을 자유롭게 확장할 수 있습니다(`High Contrast (고대비)`, `Pastel (파스텔)` 기본 포함).

### 내장 로컬 MCP 서버 & AI 자동 테스트 연동 *(Test Preview)*: AI 에이전트 기반 데스크톱 UI 검증
#### 상세 설명
- 내장 로컬 Streamable HTTP MCP 서버(`127.0.0.1:47891`, 기본 `OFF`, Bearer 토큰 인증 및 `Origin`/`Host` 검증)와 25종 MCP Tool(데모 미디어 자동 생성 `demo_image` 포함), 그리고 독립 `stdio` MCP 서버(`mouse_moon_mcp`)로 AI 클라이언트가 데스크톱 UI 검증과 홍보 미디어 생성을 자동화할 수 있습니다.
- 자동 테스트 중 사용자가 마우스·키보드를 입력하면 즉시 일시정지해 입력을 양보하고, 상단 4색 AI 추천 배지(`Ctrl + Shift + R` 또는 클릭)로 안전하게 재개할 수 있습니다.
- Python 고속 러너(`ai_client/python_runner`)와 Tier 1~3 계층형 오라클, 공개 데모 타깃 앱(`mouse_moon_sandbox`)을 함께 제공합니다.

---

## 사용방법

1. [최신 릴리즈](https://github.com/Girjae/mouse_moon/releases/latest)에서 단일 실행 파일과 프리셋 파일(`shortcuts.json`, `themes.json`)을 다운로드해 실행합니다. (시스템 트레이에 좌상향 마우스 커서 + 브랜치 아이콘이 상주합니다.)
2. **노드 생성**: 바탕화면이나 원하는 앱 창 위에서 `Ctrl + Shift + 좌클릭`하면 해당 위치에 거점 노드가 생성됩니다. (하나의 창에 여러 개 생성 가능)
3. **노드 이동**: 핀 헤드 원 내부를 `5px` 이상 드래그해 원하는 위치로 옮깁니다. (단순 클릭은 아래 버튼으로 통과)
4. **메뉴 열기 및 순간이동**: 노드 핀·브랜치 노드·Free Branch 위에 커서를 잠시 멈추거나 `Ctrl + Shift + M`을 눌러 팝업 메뉴를 열고, `WARP TARGETS` 항목에 호버·클릭 또는 `Enter`로 즉시 이동합니다.

<details>
<summary>세부 설정, 트레이 메뉴 및 단축키 보기</summary>

### 팝업 메뉴 구성 (`WARP TARGETS` / `MACROS` / `SYSTEM SETTINGS`)
- **Macro mgmt**: 다중 스텝 매크로 생성·편집·삭제, `Key Combo` 직접 기록(`Alt + PrintScreen` 포함) 및 `shortcuts.json` 앱별 프리셋 선택
- **Delete Node**: 선택된 노드 삭제 (`Ctrl + Shift + M` 비연결 팝업에서는 비활성화)
- **Rename Node**: 선택된 노드 이름 변경
- **Clear Window Nodes**: 현재 선택된 노드가 속한 창(또는 바탕화면)의 모든 노드 일괄 삭제
- **Delete All Nodes**: 모든 노드 삭제
- **Resp. Time**: `WARP TARGETS` 호버 순간이동 반응 시간 (`Low` / `Medium` / `High`)
- **Satellite**: Quick Warp 목적지 전환 (`ON`: 브랜치 마지막 커서 위치 / `OFF`: 노드 거점 위치, `120px` 이상 거리에서 자기 거점 복귀 지원)
- **Nodes (Show / Hide)**: 화면의 모든 거점 노드 표시/숨김 전환 (기본 `Show`)
- **Ghost Line**: 거점 노드와 브랜치 노드 연결선 표시 전환 (기본 `OFF`)
- **Free Branch**: 거점 노드가 없는 창·바탕화면(또는 `Nodes: Hide` 상태)에서 커서를 추종하는 독립 브랜치 활성화 전환 (기본 `ON`)
- **Exit**: Mouse Moon 종료

### 시스템 트레이 우클릭 메뉴
- **Quick Warp: ON / OFF** (트레이 좌클릭으로도 즉시 토글)
- **Theme**: `Classic`, `Vivid`, `Rainbow`, 외부 `themes.json` 프리셋, `Custom...` 색상 설정 창
- **Start with Windows**: Windows 자동 실행 토글
- **Restart as Admin**: 관리자 권한 앱 위에서 동작하기 위한 승격 재시작
- **Debug Log**: 비동기 진단 상세 로그 ON/OFF
- **MCP Server / Export Test Profile... / Load Test Profile...**: 내장 로컬 MCP 서버 및 자동 테스트 전용 프로필 관리 (종료 시 기본 프로필 자동 복귀)

### 단축키
- `Ctrl + Shift + Q`: Quick Warp 활성화/비활성화
- `Ctrl + Shift + 좌클릭`: 커서 위치에 거점 노드 생성
- `Ctrl + Shift + M`: 현재 커서 위치에 팝업 메뉴 표시
- `Ctrl + Shift + R`: 자동 테스트 중 사용자 개입 일시정지 시 AI 추천 재개 승인
- 팝업 메뉴 내 `↑` / `↓`: 항목 선택 이동
- 팝업 메뉴 내 `←` / `→`: 설정 값 변경 (`SYSTEM SETTINGS` 접기/펼치기, `Resp. Time`, `Satellite`, `Nodes`, `Ghost Line`, `Free Branch`)
- 팝업 메뉴 내 `Enter` / `ESC`: 선택 항목 실행 / 팝업 닫기 (매크로 실행 중 `ESC`는 비상 정지)

</details>

---

## 핵심기술

- **무할당 고속 HUD 오버레이 렌더링**: WPF `DrawingVisual` 단일 비주얼 호스트와 사전 `Freeze`된 브러시·펜 캐시로 매 프레임 GC 할당을 최소화하고, DPI·멀티모니터 가상 화면 좌표를 정밀 동기화합니다.
- **Win32 저수준 입력 훅 & 지능형 Z-Order/가림 제어**: `WH_MOUSE_LL` / `WH_KEYBOARD_LL` 전역 훅, 커서 속도 필터·진입 체류(Dwell)·대각선 추종 반사, 실시간 `WindowFromPoint` + `GW_HWNDPREV` Z-Order 가림 판정, 그리고 `SetWindowPos(HWND_TOPMOST, SWP_NOACTIVATE)` 자동 복구 가드를 결합했습니다.
- **Template / Instance 분리 아키텍처**: 영구 설계도(`node_template_t`)와 런타임 창 인스턴스(`regional_node_t`)를 분리하고 임시 파일 교체(Atomic Move)로 프로필·상태 JSON 손상을 원천 차단합니다.
- **로컬 MCP 서버 & 계층형 자동 테스트 엔진**: 외부 의존성 없는 `127.0.0.1` `TcpListener` Streamable HTTP MCP 서버(Constant-Time Bearer 인증·`Origin`/`Host` 차단), `BitBlt` 픽셀 Diff·`IsHungAppWindow` 관측, Python SDK(`ai_client/python_runner`) 및 Tier 1~3 오라클을 통합했습니다.

---

## 변경이력

> **SNS 자동 홍보 태그 (`snsie`)**  
> - 기본 정책: `Major` · `Minor` 버전 변경 시(`vX.Y.0`) 자동 홍보 캠페인 생성 / `Patch` · `Build` 변경 시(`vX.Y.Z`, `vX.Y.Z.B`) 자동 건너뜀  
> - `sns_skip`: 버전 이름과 같은 줄에 표기하면 Major/Minor 변경이어도 홍보를 건너뜁니다. (예: `### v1.2.0 sns_skip`)  
> - `sns_force`: 버전 이름과 같은 줄에 표기하면 Patch/Build 변경이어도 홍보 캠페인을 생성합니다. (예: `### v1.2.1 sns_force`)

### v2.3.3
#### Highlights
- `README.md`와 `snsie` SNS 자동화용 대표 미디어 3종(`hero.png`, `demo.gif`, `demo.mp4`)을 외부 MCP 호출 1회로 무인·격리 생성하는 `demo_image` 파이프라인을 구현했습니다.
- 내장 Streamable HTTP MCP 서버(25번째 도구)와 독립 `stdio` MCP 서버(`mouse_moon_mcp`) 양쪽에서 동일한 `demo_image` 도구를 지원하며, `README.md`에 `./demo.gif`를 활성화했습니다.

#### Details
- **인메모리 격리 HUD 렌더링 (`demo_media_generator.cs`)**: 전용 STA 스레드에서 1280×720 가상 워크스페이스(불투명 월페이퍼 `A=255` + 다크 에디터 + 크롬 빈 화면 `New Tab`) 위에 실제 `hud_t`·`theme_manager_t`·`menu_layout_t`와 벡터 커서를 합성해 실행 중인 앱·포커스·전역 훅에 영향을 주지 않고 6-씬(25 VFR 키프레임) 스토리보드를 생성합니다.
- **듀얼 MCP 진입점 & `mouse_moon_mcp` 프로젝트 추가**: `mcp_tool_router_t` / `MainWindow.McpBridge`에 `demo_image` 도구를 등록하고, 앱을 띄우지 않고도 호출할 수 있는 `stdio` JSON-RPC 2.0 서버 `mouse_moon_mcp`를 솔루션에 추가했습니다(UTF-8 BOM 입력 대응).
- **`Gyan.FFmpeg` 자동 탐색 & 안전한 백업·교체**: 6단계 FFmpeg 자동 탐색, VFR 2-pass `demo.gif` 및 30fps `libx264 yuv420p` `demo.mp4` 인코딩, 전 산출물 성공 후 `<output_dir>/backup/` 타임스탬프 백업·원자적 교체를 구현했습니다.
- **배포·문서·테스트 정비**: `publish.bat`에 `hero.png`·`demo.gif`·`demo.mp4` 복사 추가, `.gitignore`에 `backup/` 추가, 설계서(`antigravity/sds_demo_image.md`) 작성 및 자동화 테스트(`demo_media_tests.cs`)를 추가했습니다.

### v2.3.2
#### Highlights
- 길재소프트 제품 문서 표준(`PRODUCT_README_GUIDE.md`)에 맞춰 `README.md` 구조(한/영 앵커, 2계층 주요기능, 핵심기술, 공식채널)와 대표 스크린샷 경로(`./hero.png`)를 정비했습니다.

#### Details
- `README.md`를 `snsie` 자동 홍보 연동 표준 목차로 재구성하고 개인 이메일을 제거해 GitHub Issues 및 길재소프트 공식 채널로 문의 창구를 통합했습니다.
- 대표 스크린샷을 루트 `./hero.png`로 이동하고 `publish.bat` 및 솔루션 항목(`mouse_moon.sln`)에 반영했습니다.

### v2.3.1
#### Highlights
- YouTube 전체화면 전환·브라우저·Windows 쉘 이벤트 이후 HUD 오버레이가 타 창 뒤로 밀려 거점 노드가 보이지 않던 문제를 `HWND_TOPMOST` 자동 복구로 해결했습니다.
- 매크로 편집창에서 `Alt + PrintScreen` 단축키 직접 기록과 공용 프리셋 선택을 지원하고, `After Macro: Stay` 최종 위치 이동 및 `Clear Window Nodes` 메뉴를 추가했습니다.
- 시스템 트레이 로고를 좌상향 마우스 커서와 우하단 브랜치 점 디자인으로 리뉴얼했습니다.

#### Details
- **HUD 오버레이 `Topmost` Z-Order 자동 복구**: 50ms 창 동기화 루프 및 노드 생성·텔레포트 직후 `WS_EX_TOPMOST` 상실이나 타 앱 창의 상위 침범을 감지해 `SetWindowPos(HWND_TOPMOST, SWP_NOACTIVATE)`로 포커스 방해 없이 최상단으로 복구합니다(모달/트레이 메뉴·작업표시줄 보호 및 쿨다운 적용).
- **오버레이·가림 진단 로그 보강**: Topmost 복구 시 `[WARN]` 로그(`overlay_topmost_restored`)를 기록하고, `Debug Log: ON`에서 노드의 `occluded` 상태 변화 시 원인 창 정보를 `[DEBUG]`로 남깁니다.
- **`Alt + PrintScreen` 단축키 캡처 및 공용 프리셋**: `PreviewKeyUp` 보완으로 `Key.Snapshot` 계열 키를 직접 등록할 수 있게 했으며, 내장 Common 및 `shortcuts.json`에 `Capture Window (Alt + PrintScreen)` / `Capture Screen (PrintScreen)`을 추가했습니다.
- **매크로 `After Macro: Stay` 최종 위치 이동 보강**: 같은 창 연속 `Key Combo`나 인터랙티브 대기 이후에도 커서를 마지막 스텝 대상 노드 위치로 확실히 이동·동기화합니다.
- **팝업 메뉴 `Clear Window Nodes` 추가**: `Delete All Nodes` 바로 위에 현재 선택된 노드의 창(또는 바탕화면) 노드를 일괄 삭제하는 항목을 추가했습니다.
- **트레이 아이콘 리뉴얼**: 32×32 안티앨리어싱 SDF 기반으로 좌상향 마우스 커서와 우하단 꼬리 끝 브랜치 점 아이콘을 크게 확대·적용했습니다.

<details>
<summary>이전 변경 이력 보기 (v2.3.0 ~ v1.0.1)</summary>

### v2.3.0
- **HUD 테마 기능 (`Theme`)**: 트레이 `Theme` 서브메뉴(`Classic`, `Vivid`, 노드별 8색 `Rainbow`, `Custom` 색상 다이얼로그 및 외부 `themes.json` 확장)를 추가하고 `mouse_moon_state.json`에 원자적 저장했다.
- **가려진 거점 노드 자동 숨김 / 버튼 클릭 투과 / 타이핑 중 자동 숨김**: 상위 창에 가려진 노드 자동 숨김 및 클릭 차단, 핀 헤드(`15px`) 히트 축소와 단순 클릭(`<= 5px`) 재전달, 타이핑 중 포그라운드 창 노드 자동 숨김(`90px` 이동·`1.5초` 유휴·창 전환 시 복귀)을 구현했다.
- **`.NET 10` 업그레이드**: 솔루션 전체(`mouse_moon`, `mouse_moon_sandbox`, `mouse_moon_tests`)를 `.NET 10` (`net10.0-windows10.0.19041.0`)으로 업그레이드했다.

### v2.2.2
- **`Satellite: OFF` 원거리 자기 거점 복귀 지원**: `Satellite`가 `OFF`인 상태에서 커서(팝업 기준점)가 자신의 거점 노드로부터 일정 거리(`120px`) 밖에 있을 때 `WARP TARGETS` 목록에 자기 노드도 포함되도록 추가했고, 선택 시 거점 앵커 위치로 바로 복귀할 수 있도록 개선했다.

### v2.2.1
- **노드 핀 드래그 이동 버그 수정**: `WH_MOUSE_LL` 저수준 훅이 `WM_LBUTTONDOWN`을 삼킨 상태에서는 Windows `GetAsyncKeyState(VK_LBUTTON)` 상태가 갱신되지 않아 `WM_MOUSEMOVE`에서 드래그가 즉시 취소되던 문제를 수정했다.

### v2.2.0
- **`Template ID` / `Instance ID (#1, #2)` 아키텍처 분리**: 영구 설계도(`node_template_t`)와 실행 중인 창별 노드(`regional_node_t`)를 분리해 다중 창 자동 인스턴스 생성(`#1`, `#2` 배지), 마지막 창 위치 기억, 다중 인스턴스 매크로 분리 표시(`▶ 매크로명 #1`, `#2`)를 지원했다.
- **기본 자동 저장 & Auto Test 프로필 분리**: 팝업의 `Node: Temp / Perm`과 수동 `Save Profile`을 제거하고 `mouse_moon_profile.json` 자동 저장으로 단순화했으며, 트레이 `MCP Server` 섹션 아래에 `Export Test Profile...` / `Load Test Profile...`을 배치했다.
- **팝업 메뉴 `SYSTEM SETTINGS` 접기/펼치기 UI**: 기본 상태에서 `▸ SYSTEM SETTINGS`로 접혀 팝업 크기를 최소화하고 클릭·`Enter`·`←`/`→` 키로 즉시 펼치거나 접을 수 있도록 개선했다.

### v2.1.2
- **노드 미연결 매크로 신규 삽입 모드**, **팝업 메뉴 매크로 이름순 정렬**, **전체 노드 Show/Hide 토글**, **Free Branch Node 제공**, **간헐적 클릭 잠김 현상 수정**을 적용했다.

### v2.1.1
- **멀티 창·듀얼 모니터 `Perm (App)` 노드 고정 개선**, **편집 중 브랜치 노드 거점 귀환(`90px` 이동 재추종) 및 대각선 오프셋 추종·의도적 접근 고정**을 구현했다.

### v2.1.0
- `ai_client/python_runner` Python 고속 자동 테스트 SDK(Tier 1~3 계층형 오라클), 공개 WPF 데모 앱 `mouse_moon_sandbox`, `observe_window` `bring_to_front` 옵션, 시스템 보조 창 공통 필터를 추가했다.

### v2.0.1
- 내장 로컬 Streamable HTTP MCP 서버(`127.0.0.1:47891`), 24종 MCP Tool, 세션/체크포인트 실행, 사용자 개입 일시정지/4색 추천 재개 배지, `show_hud_message` 멀티라인 안내 배너, 비동기 롤링 파일 로거, 관리자 창 UIPI 감지 및 프리뷰 기간 소프트 안내 모듈을 추가했다.

### v1.1.2
- `Ctrl + Shift + M` 단일 노드 표시 수정, 모달 다이얼로그 포그라운드 포커스 강제 확보, 매크로 인터랙티브 `Wait For` 5종, 3단계 영구/임시 노드 전환 및 `DORMANT` 자동 재바인딩을 구현했다.

### v1.1.1
- `Ctrl + Shift + 좌클릭` 다중 노드 생성, 키보드 팝업 제어(`Ctrl + Shift + M`), `Restart as Admin` 승격 재시작을 추가했다.

### v1.1.0
- `Macro mgmt` 다중 스텝 매크로, `Smart Return`/`Stay`/`Always Return` 복귀 정책, 다이얼로그 자동 감지, 앱별 `shortcuts.json` 단축키 프리셋, 속도 필터·원형 로딩 링을 도입했다.

### v1.0.1
- 시스템 트레이 상주, Windows 자동 실행, 단일 인스턴스 보장, 작업표시줄·Alt+Tab 숨김, `DrawingVisual` 고속 렌더링 및 단일 레이아웃 팝업 메뉴를 구현했다.

</details>

---

## 라이선스

> **Copyright © 2026–2027 길재소프트 주식회사 (GIRJAESOFT Co., Ltd.). All rights reserved.**

- **개인 및 비영리 기관**: 무료 (비상업적 개인 사용, 교육·연구·비영리 목적)
- **영리 기관 (기업·법인 등)**: 유료 (상업적 업무 환경에서의 사용 및 사내 배포 시 별도 상업용 라이선스 필요)
- 무단 재배포 및 상업적 재판매는 금지됩니다. 상업용 라이선스 및 기업 도입 문의는 길재소프트 공식 홈페이지를 이용해 주세요.

---

## 특이사항

- **특허**: 대한민국 특허 출원 중
- **프리뷰 기능 안내 (`Macro` / `MCP·자동 테스트`)**: 프리뷰 기간(`2029.12.31`까지) 동안 제공되며, 만료 후에도 `Quick Warp`와 해당 기능은 소프트 안내 메시지와 함께 계속 사용할 수 있습니다.
- **시스템 요구사항**: Windows 10 / Windows 11 (64-bit, `.NET 10` 런타임 포함 단일 실행 파일 배포)

---

## 공식채널

- **공식 홈페이지 & 기업/라이선스 문의**: https://girjaesoft.com/
- **공식 제품 페이지**: https://girjaesoft.com/product/mouse-moon/
- **기술 위키**: https://wiki.girjaesoft.com/
- **버그 제보 · 기능 제안**: https://github.com/Girjae/mouse_moon/issues
- **YouTube**: https://www.youtube.com/@girjaesoft
- **LinkedIn**: https://www.linkedin.com/company/girjaesoft/
- **X (Twitter)**: https://x.com/xGirjaesoft
- **Naver 블로그**: https://blog.naver.com/girjae

---

# Mouse Moon (English)

> **"A mouse cursor that zips right to where you want."**

[한국어](#mouse-moon-마우스-문) | [English](#background) · [Latest Release](https://github.com/Girjae/mouse_moon/releases/latest) · [Product Page](https://girjaesoft.com/product/mouse-moon/)

---

## Screenshots

![Mouse Moon Main Screen](./hero.png)

![Mouse Moon Demo](./demo.gif)

---

## Background

### Why Mouse Moon
- Working across dual/wide monitors and overlapping windows forces constant long-distance pointer travel and window switching, breaking flow and adding wrist fatigue.
- Everyday boomerang tasks—such as skipping a YouTube ad while drafting in MS Word, or inserting and styling captions repeatedly—require jumping to another target, acting, and returning immediately to the exact editing spot.
- Existing overlay or macro tools often block clicks on underlying buttons, cover text being typed in prompts, or lose alignment when windows close, relaunch, or spawn multiple instances.

### Meaning of the Name
- **Moon** carries a double meaning: the **moon** in English, and **"mun" (문, meaning gate/door)** in Korean.
- It captures both the Branch Node orbiting around your mouse cursor like the moon around the Earth, and the Quick Warp feature that teleports your cursor to any destination as if stepping through a gate into another space.

---

## Key Features

### Quick Warp (Cursor Teleportation): Jump across windows and coordinates on hover or click
#### Details
- Press `Ctrl + Shift + Left Click` on the desktop or any window to place multiple Regional Nodes freely.
- Hover briefly over a Regional Node, trailing **Branch Node**, or standalone **Free Branch**—or press `Ctrl + Shift + M`—to open `WARP TARGETS` and teleport instantly (automatically restoring and focusing the target window).
- Toggle `Satellite` to land at either the branch's last cursor position (`ON`) or the pinned anchor (`OFF`, including self-node return when opened `> 120px` away).

### Node Macro (Multi-Step Automation): Chain clicks, shortcuts, interactive waits, and smart return
#### Details
- Combine mouse actions (`Left/Double/Right Click`, `Move Only`) and keyboard shortcuts (`Key Combo`, including `Alt + PrintScreen` and auto-matched `shortcuts.json` presets) across multiple windows.
- Supports 5 interactive `Wait For` triggers (`Dialog Close`, `Click (L/R)`, `Left Click`, `Enter Key`, `Drag Drop (Selection)`) and post-macro return policies (`Smart Return`, `Stay`, `Always Return`), with instant `ESC` emergency abort.

### Persistent Profiles & Multi-Window Restoration (`Template` / `Instance`): Survive relaunches and duplicate windows
#### Details
- Separates persistent blueprints (`node_template_t`) from live per-window runtime nodes (`regional_node_t`), automatically spawning `#1` / `#2` instances across multiple windows of the same app (e.g., Visual Studio, Edge).
- Auto-saves atomically to `mouse_moon_profile.json` and automatically rebinds `DORMANT` nodes using DPI-100% edge-anchored coordinates when apps or scheduled sub-windows reopen.

### Non-Intrusive Smart Overlay: Occlusion hiding, typing auto-hide, button click pass-through, and Topmost recovery
#### Details
- **Occlusion Auto-Hide**: Automatically hides regional nodes covered by upper windows and blocks hidden nodes from intercepting upper-window clicks or hovers while keeping them reachable in `WARP TARGETS`.
- **Typing Auto-Hide**: Automatically hides the foreground window's nodes and branch while typing in prompts or editors, restoring on `90px` mouse movement, `1.5s` idle, or window switch.
- **Button Click Pass-Through**: Matches pin hit radius to the visual pin head (`15px`) so buttons at the needle tip receive clicks natively, and replays simple clicks (`<= 5px`) on the pin head through to underlying buttons.
- **Automatic Topmost Recovery**: Restores `HWND_TOPMOST` without stealing focus whenever fullscreen video transitions or Windows shell events demote the overlay.

### HUD Theme System (`Theme`): Customize node, branch, progress ring, and label colors live
#### Details
- Switch live from the system tray `Theme` submenu between **`Classic`**, **`Vivid`**, per-node 8-color **`Rainbow`**, and an interactive **`Custom`** color dialog with 6 color slots and split Dark/Light preview.
- Extend presets freely via external `themes.json` beside the executable or in `%AppData%\MouseMoon\` (ships with `High Contrast` and `Pastel`).

### Built-in Local MCP Server & AI Auto-Test *(Test Preview)*: Deterministic desktop UI verification
#### Details
- Provides a local Streamable HTTP MCP server (`127.0.0.1:47891`, OFF by default, Bearer token auth + `Origin`/`Host` validation) with 25 MCP tools (including automated `demo_image` media generation), plus a standalone `stdio` MCP server (`mouse_moon_mcp`), for step/checkpoint UI verification, pixel-diff observation, `IsHungAppWindow` health checks, and deterministic promo media builds.
- Real-time user input immediately yields control and pauses execution with a top-center 4-color AI resume badge (`Ctrl + Shift + R` or click), accompanied by the Python fast runner (`ai_client/python_runner`), Tier 1–3 oracle, and open demo app (`mouse_moon_sandbox`).

---

## Usage

1. Download the portable single executable and preset files (`shortcuts.json`, `themes.json`) from the [Latest Release](https://github.com/Girjae/mouse_moon/releases/latest) and run it. (A top-left cursor + branch dot icon appears in the system tray.)
2. **Create a Node**: Press `Ctrl + Shift + Left Click` on the desktop or any window.
3. **Move a Node**: Drag the pin head (`> 5px`) to reposition it. (Simple clicks pass through to underlying buttons.)
4. **Open Menu & Warp**: Pause briefly over a pin, branch, or Free Branch—or press `Ctrl + Shift + M`—then hover, click, or press `Enter` on a `WARP TARGETS` item to teleport.

<details>
<summary>Detailed Settings, Tray Menu & Keyboard Shortcuts</summary>

### Popup Menu (`WARP TARGETS` / `MACROS` / `SYSTEM SETTINGS`)
- **Macro mgmt**: Create, edit, and delete multi-step macros, capture shortcuts directly (including `Alt + PrintScreen`), or pick app-specific `shortcuts.json` presets.
- **Delete Node**: Deletes the selected node (disabled in detached `Ctrl + Shift + M` popups).
- **Rename Node**: Renames the selected node.
- **Clear Window Nodes**: Deletes all nodes belonging to the selected node's window (or desktop).
- **Delete All Nodes**: Deletes all nodes.
- **Resp. Time**: Configures hover dwell delay (`Low` / `Medium` / `High`).
- **Satellite**: `ON` warps to the branch's last cursor position; `OFF` warps to the regional node anchor (with self-node return when `> 120px` away).
- **Nodes (Show / Hide)**: Globally shows or hides all regional pins (default `Show`).
- **Ghost Line**: Shows or hides the line between a regional node and its branch (default `OFF`).
- **Free Branch**: Enables the standalone trailing branch in windows without nodes or while hidden (default `ON`).
- **Exit**: Closes Mouse Moon.

### System Tray Right-Click Menu
- **Quick Warp: ON / OFF** (also toggled by left-clicking the tray icon)
- **Theme**: `Classic`, `Vivid`, `Rainbow`, external `themes.json` presets, and `Custom...` dialog
- **Start with Windows**: Toggles Windows startup registration
- **Restart as Admin**: Relaunches elevated to operate over Administrator windows
- **Debug Log**: Toggles verbose asynchronous diagnostic file logging
- **MCP Server / Export Test Profile... / Load Test Profile...**: Controls the local MCP endpoint and isolated test profiles (restores default profile when MCP turns OFF)

### Keyboard Shortcuts
- `Ctrl + Shift + Q`: Toggle Quick Warp ON / OFF
- `Ctrl + Shift + Left Click`: Create a regional node at cursor
- `Ctrl + Shift + M`: Open popup menu at cursor
- `Ctrl + Shift + R`: Approve AI-recommended resume when auto-test is paused by user input
- `Up` / `Down` in popup: Navigate menu items
- `Left` / `Right` in popup: Adjust values (`SYSTEM SETTINGS` expand/collapse, `Resp. Time`, `Satellite`, `Nodes`, `Ghost Line`, `Free Branch`)
- `Enter` / `ESC` in popup: Execute selected item / dismiss popup (`ESC` cancels a running macro)

</details>

---

## Core Technologies

- **Zero-Allocation HUD Overlay**: Single WPF `DrawingVisual` host with pre-frozen brushes/pens and DPI-aware virtual multi-monitor coordinate mapping.
- **Win32 Low-Level Hooks & Smart Z-Order/Occlusion Engine**: `WH_MOUSE_LL` / `WH_KEYBOARD_LL` hooks with cursor velocity filtering, diagonal trailing reflection, real-time `WindowFromPoint` + `GW_HWNDPREV` occlusion detection, and non-activating `SetWindowPos(HWND_TOPMOST)` recovery guard.
- **Template / Instance Lifecycle & Atomic Persistence**: Decoupled blueprint/instance model with atomic temp-file-and-rename JSON writes to protect profiles and state files.
- **Built-in Local MCP Server & Tiered Auto-Test Oracle**: Zero-dependency `127.0.0.1` `TcpListener` Streamable HTTP MCP server (constant-time Bearer auth, `Origin`/`Host` blocking), `BitBlt` pixel diff & `IsHungAppWindow` probes, Python SDK (`ai_client/python_runner`), and Tier 1–3 oracle.

---

## Release Notes

> **SNS Auto-Promotion Tags (`snsie`)**  
> - Default policy: Auto-generates SNS campaigns on `Major` / `Minor` releases (`vX.Y.0`); skips `Patch` / `Build` releases (`vX.Y.Z`, `vX.Y.Z.B`) by default.  
> - `sns_skip`: Append to the version heading to skip promotion on a Major/Minor release (e.g., `### v1.2.0 sns_skip`).  
> - `sns_force`: Append to the version heading to force promotion on a Patch/Build release (e.g., `### v1.2.1 sns_force`).

### v2.3.3
#### Highlights
- Implemented the `demo_image` automated media generation MCP pipeline to produce `hero.png`, `demo.gif`, and `demo.mp4` headlessly and deterministically for `README.md` and `snsie` SNS automation.
- Exposed `demo_image` through both the built-in Streamable HTTP MCP server (25th tool) and a new standalone `stdio` MCP server (`mouse_moon_mcp`), and enabled `./demo.gif` in `README.md`.

#### Details
- **In-Memory Isolated HUD Rendering (`demo_media_generator.cs`)**: Renders a 1280×720 virtual workspace (opaque wallpaper `A=255`, dark Editor window, and blank Google Chrome `New Tab` window) composited with the real `hud_t`, `theme_manager_t`, `menu_layout_t`, and vector cursor on a dedicated STA thread—producing a 6-scene (25 VFR keyframes) storyboard with zero impact on running apps, focus, or global hooks.
- **Dual MCP Entrypoints & `mouse_moon_mcp`**: Registered `demo_image` in `mcp_tool_router_t` / `MainWindow.McpBridge` and added the standalone `stdio` JSON-RPC 2.0 server `mouse_moon_mcp` to the solution (with UTF-8 BOM handling).
- **`Gyan.FFmpeg` Auto-Discovery & Atomic Backup/Swap**: Added 6-step FFmpeg discovery, VFR 2-pass `demo.gif` and 30fps `libx264 yuv420p` `demo.mp4` encoding, and timestamped `<output_dir>/backup/` backup with atomic file replacement after all outputs succeed.
- **Packaging, Docs & Tests**: Updated `publish.bat` to copy `hero.png`/`demo.gif`/`demo.mp4`, added `backup/` to `.gitignore`, documented the architecture in `antigravity/sds_demo_image.md`, and added automated tests (`demo_media_tests.cs`).

### v2.3.2
#### Highlights
- Standardized `README.md` structure (bilingual anchors, 2-tier Key Features, Core Technology, official channels) and moved the hero screenshot to `./hero.png` per `PRODUCT_README_GUIDE.md`.

#### Details
- Reorganized `README.md` for `snsie` automation compatibility and replaced personal email contact with GitHub Issues and GIRJAESOFT official channels.
- Moved the main screenshot to `./hero.png` and updated `publish.bat` and `mouse_moon.sln`.

### v2.3.1
#### Highlights
- Added automatic HUD overlay `HWND_TOPMOST` Z-order recovery so fullscreen video transitions or Windows shell events never leave regional nodes hidden behind regular windows.
- Added `Alt + PrintScreen` shortcut recording & Common presets, improved `After Macro: Stay` final cursor alignment, and added `Clear Window Nodes` to the popup menu.
- Refreshed the system tray logo to an enlarged top-left mouse cursor with a trailing branch dot.

#### Details
- **Automatic HUD Overlay `Topmost` Z-Order Recovery**: Detects `WS_EX_TOPMOST` loss or regular app windows rising above the overlay in the 50ms sync loop and right after node creation/teleportation, restoring `HWND_TOPMOST` via `SetWindowPos(..., SWP_NOACTIVATE)` without stealing focus.
- **Overlay & Occlusion Diagnostic Logging**: Logs `[WARN]` (`overlay_topmost_restored`) on recovery and `[DEBUG]` (`node_Sync_occlusion_state_`) with covering window details when `Debug Log: ON`.
- **`Alt + PrintScreen` Shortcut Capture & Presets**: Added `PreviewKeyUp` capture for `Key.Snapshot` in `Macro mgmt` and added `Capture Window (Alt + PrintScreen)` / `Capture Screen (PrintScreen)` to built-in Common and `shortcuts.json` presets.
- **Macro `After Macro: Stay` Final Position Alignment**: Moves and syncs the cursor to the final step's destination even after same-window `Key Combo` steps or interactive waits.
- **Popup Menu `Clear Window Nodes`**: Added right above `Delete All Nodes` to remove all nodes in the selected node's window (or desktop).
- **Refreshed System Tray Icon**: Replaced the top-right arrow with an enlarged 32×32 SDF-rendered top-left mouse cursor and trailing branch dot.

<details>
<summary>View Earlier Release Notes (v2.3.0 ~ v1.0.1)</summary>

### v2.3.0
- **HUD Theme System**: Added the tray `Theme` submenu (`Classic`, `Vivid`, per-node 8-color `Rainbow`, interactive `Custom` dialog, and external `themes.json` presets) with atomic persistence in `mouse_moon_state.json`.
- **Occluded Node Auto-Hide, Button Click Pass-Through & Typing Auto-Hide**: Added automatic hiding and click blocking for occluded nodes, tightened pin hit radius (`15px`) with simple click (`<= 5px`) replay, and foreground node auto-hiding while typing (`90px` move / `1.5s` idle / window switch restore).
- **`.NET 10` Upgrade**: Upgraded the entire solution (`mouse_moon`, `mouse_moon_sandbox`, `mouse_moon_tests`) to `.NET 10` (`net10.0-windows10.0.19041.0`).

### v2.2.2
- **Self-Node Return Target When `Satellite: OFF`**: Included the owning regional node in `WARP TARGETS` when `Satellite` is `OFF` and the popup opens beyond `120px` from its anchor.

### v2.2.1
- **Fixed Node Pin Drag Cancellation**: Removed the `GetAsyncKeyState(VK_LBUTTON)` check inside `WM_MOUSEMOVE` during swallowed low-level hook drags.

### v2.2.0
- **`Template ID` / `Instance ID (#1, #2)` Architecture**: Separated blueprints from live per-window instances, supporting `#1`/`#2` multi-window badges, last-window-wins position commits, and per-instance macro expansion (`▶ Macro #1`, `#2`).
- **Simplified Auto-Save & Auto Test Profile Isolation**: Auto-saved to `mouse_moon_profile.json` by default and grouped `Export Test Profile...` / `Load Test Profile...` under `MCP Server`.
- **Collapsible `SYSTEM SETTINGS` in Popup Menu**: Collapsed `SYSTEM SETTINGS` by default with in-place click/`Enter`/`Left`/`Right` toggling.

### v2.1.2
- Added insert mode for unlinked nodes in `Macro mgmt`, alphabetical macro sorting, global `Nodes: Show / Hide` toggle, standalone **Free Branch** node, and intermittent click-lock fixes.

### v2.1.1
- Improved multi-window/dual-monitor `Perm (App)` node pinning, typing branch retreat with `90px` wake-up, diagonal trailing offset, and approach freeze.

### v2.1.0
- Added `ai_client/python_runner` Python auto-test SDK (Tier 1–3 oracle), open WPF demo app `mouse_moon_sandbox`, `observe_window` `bring_to_front`, and unified ignored-window filtering.

### v2.0.1
- Added the built-in local Streamable HTTP MCP server (`127.0.0.1:47891`), 24 MCP tools, session/checkpoint runner, user-interrupt pause with 4-color AI resume badge, `show_hud_message` guidance banners, asynchronous rolling file logger, and elevated-window UIPI prompt.

### v1.1.2
- Fixed single-node `Ctrl + Shift + M` listing, enforced modal foreground focus, added 5 interactive `Wait For` triggers, 3-state persistence, and `DORMANT` auto-rebinding.

### v1.1.1
- Switched node creation to `Ctrl + Shift + Left Click`, added keyboard popup navigation (`Ctrl + Shift + M`), and added `Restart as Admin` with safe mutex handoff.

### v1.1.0
- Added `Macro mgmt` multi-step macros, `Smart Return`/`Stay`/`Always Return` policies, dialog detection, `shortcuts.json` presets, and hover speed filter / progress ring.

### v1.0.1
- Added system tray residence, Windows auto-start, single-instance guard, taskbar/Alt+Tab hiding, `DrawingVisual` rendering, and unified popup layout.

</details>

---

## License

> **Copyright © 2026–2027 길재소프트 주식회사 (GIRJAESOFT Co., Ltd.). All rights reserved.**

- **Personal & Non-Profit Use**: Free (non-commercial personal use, academic, research, and non-profit organizations)
- **Commercial / For-Profit Organizations**: Paid license required (commercial use and internal enterprise deployment)
- Unauthorized redistribution or commercial resale is prohibited. For commercial licensing or enterprise inquiries, please visit the GIRJAESOFT official website.

---

## Notes

- **Patent**: Patent Pending (Republic of Korea)
- **Preview Features (`Macro` / `MCP & Auto-Test`)**: Provided under a preview period through `2029.12.31`; after expiration, `Quick Warp` and these features remain available with a soft notice.
- **System Requirements**: Windows 10 / Windows 11 (64-bit, self-contained `.NET 10` single-file executable)

---

## Official Channels

- **Official Website & Business / Licensing Inquiries**: https://girjaesoft.com/
- **Official Product Page**: https://girjaesoft.com/product/mouse-moon/
- **Tech Wiki**: https://wiki.girjaesoft.com/
- **Bug Reports & Feature Requests**: https://github.com/Girjae/mouse_moon/issues
- **YouTube**: https://www.youtube.com/@girjaesoft
- **LinkedIn**: https://www.linkedin.com/company/girjaesoft/
- **X (Twitter)**: https://x.com/xGirjaesoft
- **Naver Blog**: https://blog.naver.com/girjae