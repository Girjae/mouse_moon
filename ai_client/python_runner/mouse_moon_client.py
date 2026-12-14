"""Mouse Moon 내장 로컬 Streamable HTTP MCP 서버용 고속 Python 클라이언트이다."""

from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class mcp_call_result_t:
    """MCP tools/call 응답의 구조화 데이터와 첨부 PNG 이미지를 함께 담는다."""

    mp_tool_name: str
    mp_is_error_flag: bool
    mp_data: dict[str, Any]
    mp_raw_text: str
    mp_image_bytes_list: list[bytes] = field(default_factory=list)


class mouse_moon_client_t:
    """Mouse Moon MCP 서버(127.0.0.1)와 JSON-RPC over HTTP로 통신한다."""

    def __init__(
        self,
        endpoint_url: str | None = None,
        bearer_token: str | None = None,
        timeout_sec: float = 30.0,
    ) -> None:
        if timeout_sec <= 0.0:
            raise ValueError(f"timeout_sec는 양수여야 한다: {timeout_sec}")

        resolved_endpoint, resolved_token = self.client_Resolve_connection_(endpoint_url, bearer_token)
        self.my_endpoint_url: str = resolved_endpoint
        self.my_bearer_token: str = resolved_token
        self.my_timeout_sec: float = timeout_sec
        self.my_rpc_id_counter: int = 0
        self.my_mcp_session_header: str | None = None
        self.my_server_version: str = "unknown"

    @staticmethod
    def client_Get_default_runtime_path() -> Path:
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if not local_app_data:
            raise RuntimeError("LOCALAPPDATA 환경변수를 찾을 수 없다.")
        return Path(local_app_data) / "MouseMoon" / "mcp_runtime.json"

    @staticmethod
    def client_Get_default_config_path() -> Path:
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if not local_app_data:
            raise RuntimeError("LOCALAPPDATA 환경변수를 찾을 수 없다.")
        return Path(local_app_data) / "MouseMoon" / "mcp_config.json"

    def client_Resolve_connection_(
        self,
        endpoint_url: str | None,
        bearer_token: str | None,
    ) -> tuple[str, str]:
        # 명시적 인자가 없으면 실행 중인 Mouse Moon이 기록한 mcp_runtime.json을 우선 읽는다.
        resolved_url = endpoint_url
        resolved_token = bearer_token

        runtime_path = self.client_Get_default_runtime_path()
        if (not resolved_url or not resolved_token) and runtime_path.is_file():
            raw = json.loads(runtime_path.read_text(encoding="utf-8"))
            resolved_url = resolved_url or str(raw.get("endpoint") or "").strip()
            resolved_token = resolved_token or str(raw.get("token") or "").strip()

        config_path = self.client_Get_default_config_path()
        if not resolved_token and config_path.is_file():
            cfg = json.loads(config_path.read_text(encoding="utf-8"))
            resolved_token = str(cfg.get("token") or "").strip()
            if not resolved_url:
                port = int(cfg.get("default_port") or 47891)
                resolved_url = f"http://127.0.0.1:{port}/mcp"

        if not resolved_url:
            resolved_url = "http://127.0.0.1:47891/mcp"

        if not resolved_token:
            raise RuntimeError(
                "Mouse Moon MCP 토큰을 찾지 못했다. 트레이에서 'MCP Server: ON'을 먼저 켜고 "
                f"'{runtime_path}' 생성 여부를 확인해야 한다."
            )

        return resolved_url, resolved_token

    def client_Initialize(self, client_name: str = "mouse-moon-python-runner", client_version: str = "1.0.0") -> dict[str, Any]:
        """MCP initialize 핸드셰이크를 수행해 서버 버전과 프로토콜을 확인한다."""
        payload = {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": client_name, "version": client_version},
        }
        rpc_result = self.client_Post_rpc_("initialize", payload)
        server_info = rpc_result.get("serverInfo")
        if isinstance(server_info, dict):
            self.my_server_version = str(server_info.get("version") or "unknown")
        return rpc_result

    def client_List_tools(self) -> list[dict[str, Any]]:
        rpc_result = self.client_Post_rpc_("tools/list", {})
        tools = rpc_result.get("tools")
        return tools if isinstance(tools, list) else []

    def client_Call_tool(self, tool_name: str, arguments: dict[str, Any] | None = None) -> mcp_call_result_t:
        """MCP tools/call을 실행하고 JSON 본문과 PNG 바이너리 블록을 분리해 반환한다."""
        if not tool_name or not tool_name.strip():
            raise ValueError("tool_name은 비어 있을 수 없다.")

        rpc_result = self.client_Post_rpc_(
            "tools/call",
            {"name": tool_name, "arguments": arguments or {}},
        )
        is_error_flag = bool(rpc_result.get("isError", False))
        content_list = rpc_result.get("content") or []

        text_parts: list[str] = []
        image_bytes_list: list[bytes] = []

        for block in content_list:
            if not isinstance(block, dict):
                continue
            block_type = block.get("type")
            if block_type == "text":
                text_parts.append(str(block.get("text") or ""))
            elif block_type == "image":
                b64_data = str(block.get("data") or "")
                if b64_data:
                    image_bytes_list.append(base64.b64decode(b64_data))

        raw_text = "\n".join(text_parts).strip()
        parsed_data: dict[str, Any] = {}
        if raw_text:
            try:
                loaded = json.loads(raw_text)
                if isinstance(loaded, dict):
                    parsed_data = loaded
                else:
                    parsed_data = {"value": loaded}
            except json.JSONDecodeError:
                parsed_data = {"message": raw_text}

        return mcp_call_result_t(
            mp_tool_name=tool_name,
            mp_is_error_flag=is_error_flag,
            mp_data=parsed_data,
            mp_raw_text=raw_text,
            mp_image_bytes_list=image_bytes_list,
        )

    def client_Call_tool_checked(self, tool_name: str, arguments: dict[str, Any] | None = None) -> mcp_call_result_t:
        """isError=true 응답 시 예외를 발생시켜 실패를 명시적으로 전파한다."""
        result = self.client_Call_tool(tool_name, arguments)
        if result.mp_is_error_flag:
            raise RuntimeError(f"MCP 도구 '{tool_name}' 실행 실패: {result.mp_raw_text}")
        return result

    # ---------------------------------------------------------
    # 자주 사용하는 Mouse Moon MCP 도구 편의 메서드
    # ---------------------------------------------------------

    def client_Get_status(self) -> dict[str, Any]:
        return self.client_Call_tool_checked("get_status").mp_data

    def client_List_windows(self, process_filter: str | None = None) -> list[dict[str, Any]]:
        args = {"process_filter": process_filter} if process_filter else {}
        data = self.client_Call_tool_checked("list_windows", args).mp_data
        windows = data.get("windows")
        return windows if isinstance(windows, list) else []

    def client_Find_window(
        self,
        title_contains: str | None = None,
        process_contains: str | None = None,
    ) -> dict[str, Any]:
        windows = self.client_List_windows(process_filter=process_contains)
        for win in windows:
            title = str(win.get("title") or "")
            if title_contains and title_contains.lower() not in title.lower():
                continue
            return win
        raise LookupError(
            f"조건에 일치하는 창을 찾지 못했다 (title_contains={title_contains!r}, process_contains={process_contains!r})."
        )

    def client_Observe_window(
        self,
        hwnd: str | int | None = None,
        node_id: str | None = None,
        capture: bool = True,
        bring_to_front: bool = False,
        compute_diff: bool = False,
        capture_new_dialogs: bool = False,
        roi_radius_px: int = 0,
        save_path: str | None = None,
    ) -> mcp_call_result_t:
        args: dict[str, Any] = {
            "capture": capture,
            "include_base64": capture,
            "bring_to_front": bring_to_front,
            "compute_diff": compute_diff,
            "capture_new_dialogs": capture_new_dialogs,
            "roi_radius_px": roi_radius_px,
        }
        if hwnd is not None:
            args["hwnd"] = hwnd
        if node_id:
            args["node_id"] = node_id
        if save_path:
            args["save_path"] = save_path
        return self.client_Call_tool_checked("observe_window", args)

    def client_Create_node(
        self,
        session_id: str,
        name: str,
        hwnd: str | int,
        rel_x: float,
        rel_y: float,
        tag: str | None = None,
        hud_visible: bool = False,
    ) -> str:
        if not (0.0 <= rel_x <= 1.0) or not (0.0 <= rel_y <= 1.0):
            raise ValueError(f"상대 좌표는 0.0~1.0 범위여야 한다: ({rel_x}, {rel_y})")

        args: dict[str, Any] = {
            "session_id": session_id,
            "name": name,
            "coord_mode": "WINDOW_RELATIVE",
            "hwnd": hwnd,
            "rel_x": rel_x,
            "rel_y": rel_y,
            "hud_visible": hud_visible,
        }
        if tag:
            args["tag"] = tag
        data = self.client_Call_tool_checked("create_node", args).mp_data
        node_id = str(data.get("node_id") or "")
        if not node_id:
            raise RuntimeError(f"create_node 응답에 node_id가 누락되었다: {data}")
        return node_id

    def client_Session_start(
        self,
        scenario_label: str,
        trackball_deadzone_px: float = 15.0,
        auto_cleanup_nodes: bool = True,
    ) -> str:
        data = self.client_Call_tool_checked(
            "session_start",
            {
                "scenario_label": scenario_label,
                "trackball_deadzone_px": trackball_deadzone_px,
                "auto_cleanup_nodes": auto_cleanup_nodes,
            },
        ).mp_data
        session_id = str(data.get("session_id") or "")
        if not session_id:
            raise RuntimeError(f"session_start 응답에 session_id가 누락되었다: {data}")
        return session_id

    def client_Session_load_adhoc(
        self,
        session_id: str,
        case_label: str,
        adhoc_steps: list[dict[str, Any]],
        checkpoint_step_indices: list[int] | None = None,
    ) -> dict[str, Any]:
        args: dict[str, Any] = {
            "session_id": session_id,
            "case_label": case_label,
            "adhoc_steps": adhoc_steps,
        }
        if checkpoint_step_indices is not None:
            args["checkpoint_step_indices"] = checkpoint_step_indices
        return self.client_Call_tool_checked("session_load_macro", args).mp_data

    def client_Session_run_to_checkpoint(
        self,
        session_id: str,
        capture_options: dict[str, Any] | None = None,
        stop_on_new_dialog: bool = True,
        step_timeout_ms: int = 15000,
    ) -> mcp_call_result_t:
        args: dict[str, Any] = {
            "session_id": session_id,
            "stop_on_new_dialog": stop_on_new_dialog,
            "step_timeout_ms": step_timeout_ms,
        }
        if capture_options:
            args["capture_options"] = capture_options
        return self.client_Call_tool_checked("session_run_to_checkpoint", args)

    def client_Session_run_action(
        self,
        session_id: str,
        node_id: str,
        action_type: str = "LEFT_CLICK",
        wait_type: str = "TIME_MS",
        wait_ms: int = 150,
        key_combo: str | None = None,
        capture_options: dict[str, Any] | None = None,
    ) -> mcp_call_result_t:
        args: dict[str, Any] = {
            "session_id": session_id,
            "node_id": node_id,
            "action_type": action_type,
            "wait_type": wait_type,
            "wait_ms": wait_ms,
        }
        if key_combo:
            args["key_combo"] = key_combo
        if capture_options:
            args["capture_options"] = capture_options
        return self.client_Call_tool_checked("session_run_action", args)

    def client_Session_end(self, session_id: str | None = None, cleanup_nodes: bool = True) -> dict[str, Any]:
        args: dict[str, Any] = {"cleanup_nodes": cleanup_nodes}
        if session_id:
            args["session_id"] = session_id
        return self.client_Call_tool_checked("session_end", args).mp_data

    def client_Read_clipboard(self, max_length: int = 4096) -> str:
        data = self.client_Call_tool_checked("read_clipboard", {"max_length": max_length}).mp_data
        return str(data.get("text") or "")

    def client_Show_hud_message(
        self,
        message: str,
        title: str | None = None,
        level: str = "ACTION",
        duration_ms: int = 0,
        auto_clear_on_step_complete: bool = True,
    ) -> dict[str, Any]:
        args: dict[str, Any] = {
            "message": message,
            "level": level,
            "duration_ms": duration_ms,
            "auto_clear_on_step_complete": auto_clear_on_step_complete,
        }
        if title:
            args["title"] = title
        return self.client_Call_tool_checked("show_hud_message", args).mp_data

    def client_Clear_hud_message(self) -> dict[str, Any]:
        return self.client_Call_tool_checked("show_hud_message", {"clear": True}).mp_data

    def client_Get_recent_logs(self, limit: int = 50, min_level: str = "WARN") -> list[str]:
        data = self.client_Call_tool_checked("get_recent_logs", {"limit": limit, "min_level": min_level}).mp_data
        entries = data.get("entries")
        return entries if isinstance(entries, list) else []

    def client_Post_rpc_(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        self.my_rpc_id_counter += 1
        req_body = json.dumps(
            {"jsonrpc": "2.0", "id": self.my_rpc_id_counter, "method": method, "params": params},
            ensure_ascii=False,
        ).encode("utf-8")

        headers = {
            "Authorization": f"Bearer {self.my_bearer_token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        if self.my_mcp_session_header:
            headers["Mcp-Session-Id"] = self.my_mcp_session_header

        request = urllib.request.Request(self.my_endpoint_url, data=req_body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=self.my_timeout_sec) as response:
                sid_header = response.headers.get("Mcp-Session-Id")
                if sid_header:
                    self.my_mcp_session_header = sid_header
                raw_resp = response.read().decode("utf-8")
        except urllib.error.HTTPError as ex:
            err_body = ex.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"MCP HTTP {ex.code} 오류 ({method}): {err_body}") from ex
        except urllib.error.URLError as ex:
            raise RuntimeError(f"MCP 서버({self.my_endpoint_url})에 연결하지 못했다: {ex.reason}") from ex

        decoded = json.loads(raw_resp)
        if "error" in decoded and decoded["error"] is not None:
            raise RuntimeError(f"MCP JSON-RPC 오류 ({method}): {decoded['error']}")

        result = decoded.get("result")
        if not isinstance(result, dict):
            raise RuntimeError(f"예상치 못한 MCP 응답 형식 ({method}): {decoded}")
        return result

