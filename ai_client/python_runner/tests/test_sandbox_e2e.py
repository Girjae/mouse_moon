"""Mouse Moon Sandbox 대상 Python 고속 E2E 자동 테스트 스위트(Tier 1~3 계층형 오라클 적용)이다."""

from __future__ import annotations

import sys
import time
from pathlib import Path

RUNNER_PARENT = Path(__file__).resolve().parents[2]
if str(RUNNER_PARENT) not in sys.path:
    sys.path.insert(0, str(RUNNER_PARENT))

from python_runner.mouse_moon_client import mouse_moon_client_t
from python_runner.oracle import (
    ORACLE_STATUS,
    oracle_engine_t,
    tier1_expectation_t,
    tier2_roi_expectation_t,
    tier3_ai_expectation_t,
)
from python_runner.report import report_builder_t


def _run_case_left_click_x2_(
    client: mouse_moon_client_t,
    oracle: oracle_engine_t,
    sandbox_hwnd: str,
) -> tuple[int, object]:
    start_ts = time.perf_counter()
    session_id = client.client_Session_start("PY_SANDBOX_LEFT_CLICK_X2", trackball_deadzone_px=15.0, auto_cleanup_nodes=True)
    try:
        # 1. 가려진 Sandbox 창을 전면 활성화해 깨끗한 기준 프레임을 확보한다.
        client.client_Observe_window(hwnd=sandbox_hwnd, capture=True, bring_to_front=True, compute_diff=False)

        # 2. Reset All / Left Click / Copy State 상대 좌표 동적 노드를 생성한다.
        reset_node = client.client_Create_node(session_id, "PY_Reset", sandbox_hwnd, 0.935, 0.096, tag="tc_left")
        left_node = client.client_Create_node(session_id, "PY_LeftClick", sandbox_hwnd, 0.105, 0.237, tag="tc_left")
        copy_node = client.client_Create_node(session_id, "PY_CopyState", sandbox_hwnd, 0.800, 0.096, tag="tc_left")

        # 3. 초기화 후 Left Click x2 -> Copy State를 체크포인트 단위 고속 실행한다.
        steps = [
            {"target_node_id": reset_node, "action_type": "LEFT_CLICK", "wait_type": "TIME_MS", "wait_ms": 120},
            {"target_node_id": left_node, "action_type": "LEFT_CLICK", "wait_type": "TIME_MS", "wait_ms": 100},
            {"target_node_id": left_node, "action_type": "LEFT_CLICK", "wait_type": "TIME_MS", "wait_ms": 100},
            {"target_node_id": copy_node, "action_type": "LEFT_CLICK", "wait_type": "TIME_MS", "wait_ms": 150, "checkpoint": True},
        ]
        client.client_Session_load_adhoc(session_id, "TC_PY_LEFT_CLICK_X2", steps, checkpoint_step_indices=[3])
        run_res = client.client_Session_run_to_checkpoint(
            session_id,
            capture_options={"capture": True, "include_base64": True, "compute_diff": True, "capture_new_dialogs": True},
        )
        clipboard_text = client.client_Read_clipboard()

        # 4. Tier 1(센서·Diff·클립보드) -> Tier 2(상단 상태 표시등 민트 색상 검증) -> 실패 시에만 Tier 3 에스컬레이션
        verdict = oracle.oracle_Evaluate(
            case_id="TC_PY_LEFT_CLICK_X2",
            step_payload=run_res.mp_data,
            image_bytes_list=run_res.mp_image_bytes_list,
            clipboard_text=clipboard_text,
            tier1=tier1_expectation_t(
                mp_min_diff_ratio=0.001,
                mp_expected_title_substrings=["Mouse Moon Sandbox"],
                mp_expected_clipboard_substrings=["SANDBOX_STATE", "left=2"],
            ),
            tier2=tier2_roi_expectation_t(
                mp_roi_rel_box=(0.01, 0.05, 0.35, 0.14),
                mp_expected_rgb_color=(72, 224, 180),
                mp_color_tolerance_rgb=55,
                mp_min_color_coverage_ratio=0.002,
            ),
            tier3=tier3_ai_expectation_t(
                mp_question="Left Click 카운트가 2이고 상태 배너가 정상인지 판정해 주세요.",
                mp_always_invoke_flag=False,
                mp_escalate_on_fail_flag=True,
            ),
        )
        elapsed_ms = int((time.perf_counter() - start_ts) * 1000)
        return elapsed_ms, verdict
    finally:
        client.client_Session_end(session_id, cleanup_nodes=True)


def _run_case_modal_subdialog_(
    client: mouse_moon_client_t,
    oracle: oracle_engine_t,
    sandbox_hwnd: str,
) -> tuple[int, object]:
    start_ts = time.perf_counter()
    session_id = client.client_Session_start("PY_SANDBOX_SUBDIALOG", trackball_deadzone_px=15.0, auto_cleanup_nodes=True)
    try:
        client.client_Observe_window(hwnd=sandbox_hwnd, capture=True, bring_to_front=True, compute_diff=False)

        reset_node = client.client_Create_node(session_id, "PY_Reset", sandbox_hwnd, 0.935, 0.096, tag="tc_sub")
        open_modal_node = client.client_Create_node(session_id, "PY_OpenModal", sandbox_hwnd, 0.135, 0.565, tag="tc_sub")
        copy_node = client.client_Create_node(session_id, "PY_CopyState", sandbox_hwnd, 0.800, 0.096, tag="tc_sub")

        client.client_Session_run_action(session_id, reset_node, "LEFT_CLICK", wait_ms=120)
        open_res = client.client_Session_run_action(
            session_id,
            open_modal_node,
            "LEFT_CLICK",
            wait_ms=250,
            capture_options={"capture": True, "include_base64": True, "capture_new_dialogs": True},
        )

        # 새로 열린 Sandbox Sub-Task Dialog 창을 조회한다.
        sub_win = client.client_Find_window(title_contains="Sandbox Sub-Task Dialog")
        sub_hwnd = str(sub_win["hwnd"])

        filter_node = client.client_Create_node(session_id, "PY_SubFilter", sub_hwnd, 0.30, 0.52, tag="tc_sub")
        confirm_node = client.client_Create_node(session_id, "PY_SubConfirm", sub_hwnd, 0.60, 0.85, tag="tc_sub")

        client.client_Session_run_action(session_id, filter_node, "LEFT_CLICK", wait_ms=100)
        client.client_Session_run_action(session_id, confirm_node, "LEFT_CLICK", wait_ms=200)
        final_res = client.client_Session_run_action(
            session_id,
            copy_node,
            "LEFT_CLICK",
            wait_ms=150,
            capture_options={"capture": True, "include_base64": True, "compute_diff": True, "capture_new_dialogs": True},
        )
        clipboard_text = client.client_Read_clipboard()

        # 모달 다이얼로그가 실제로 닫혔는지 창 목록에서 검증한다.
        remaining_sub = [w for w in client.client_List_windows() if "Sandbox Sub-Task Dialog" in str(w.get("title") or "")]
        if remaining_sub:
            raise AssertionError("Sandbox Sub-Task Dialog가 Confirm 이후에도 닫히지 않았다.")

        verdict = oracle.oracle_Evaluate(
            case_id="TC_PY_MODAL_SUBDIALOG",
            step_payload=final_res.mp_data,
            image_bytes_list=final_res.mp_image_bytes_list or open_res.mp_image_bytes_list,
            clipboard_text=clipboard_text,
            tier1=tier1_expectation_t(
                mp_expected_title_substrings=["Mouse Moon Sandbox"],
                mp_expected_clipboard_substrings=["sub_confirmed=1", "sub_note='SUB-OK-01'"],
            ),
            tier3=tier3_ai_expectation_t(
                mp_question="서브 다이얼로그 확인 후 메인 창 이벤트 로그에 SubDialog Confirmed가 정상 기록되었는지 판정해 주세요.",
                mp_always_invoke_flag=False,
                mp_escalate_on_fail_flag=True,
            ),
        )
        elapsed_ms = int((time.perf_counter() - start_ts) * 1000)
        return elapsed_ms, verdict
    finally:
        client.client_Session_end(session_id, cleanup_nodes=True)


def test_sandbox_e2e_suite() -> None:
    client = mouse_moon_client_t()
    client.client_Initialize()
    oracle = oracle_engine_t()
    reporter = report_builder_t("SANDBOX_PYTHON_E2E")

    sandbox_win = client.client_Find_window(title_contains="Mouse Moon Sandbox")
    sandbox_hwnd = str(sandbox_win["hwnd"])

    elapsed_1, verdict_1 = _run_case_left_click_x2_(client, oracle, sandbox_hwnd)
    reporter.report_Add_case("TC_PY_LEFT_CLICK_X2", "Left Click x2 + Tier1/Tier2 Oracle", elapsed_1, verdict_1)

    elapsed_2, verdict_2 = _run_case_modal_subdialog_(client, oracle, sandbox_hwnd)
    reporter.report_Add_case("TC_PY_MODAL_SUBDIALOG", "Modal Sub-Dialog Toggle & Confirm", elapsed_2, verdict_2)

    json_path, md_path = reporter.report_Save_atomic()
    print(f"Report saved: {md_path}")
    print(f"JSON saved:   {json_path}")

    assert verdict_1.mp_status == ORACLE_STATUS.PASS, f"TC_PY_LEFT_CLICK_X2 failed: {verdict_1.mp_reasons}"
    assert verdict_2.mp_status == ORACLE_STATUS.PASS, f"TC_PY_MODAL_SUBDIALOG failed: {verdict_2.mp_reasons}"


if __name__ == "__main__":
    test_sandbox_e2e_suite()
    print("ALL_SANDBOX_E2E_PYTHON_TESTS_PASSED")

