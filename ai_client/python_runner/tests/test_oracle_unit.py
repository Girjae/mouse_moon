"""Tier 1~3 계층형 오라클 및 원자적 리포트 생성을 오프라인으로 검증하는 단위 테스트이다."""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
from pathlib import Path

RUNNER_PARENT = Path(__file__).resolve().parents[2]
if str(RUNNER_PARENT) not in sys.path:
    sys.path.insert(0, str(RUNNER_PARENT))

from PIL import Image

from python_runner.oracle import (
    ORACLE_STATUS,
    ORACLE_TIER,
    oracle_engine_t,
    tier1_expectation_t,
    tier2_roi_expectation_t,
    tier3_ai_expectation_t,
)
from python_runner.report import report_builder_t


def _make_sample_png_(rgb: tuple[int, int, int], size: tuple[int, int] = (200, 100)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", size, rgb).save(buf, format="PNG")
    return buf.getvalue()


def test_tier1_pass_without_calling_tier3() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        engine = oracle_engine_t(evidence_dir=Path(tmp))
        payload = {
            "executed_steps": [{"send_input_ok": True}, {"send_input_ok": True}],
            "observation": {
                "target_window": {"process_alive": True, "is_hung": False, "title": "Mouse Moon Sandbox"},
                "new_windows": [],
                "diff": {"compared_flag": True, "diff_ratio": 0.045},
            },
        }
        verdict = engine.oracle_Evaluate(
            case_id="TC_UNIT_T1",
            step_payload=payload,
            clipboard_text="SANDBOX_STATE left=2 combo='Preset 01'",
            tier1=tier1_expectation_t(
                mp_min_diff_ratio=0.005,
                mp_expected_title_substrings=["Sandbox"],
                mp_expected_clipboard_substrings=["left=2"],
            ),
            tier3=tier3_ai_expectation_t(mp_question="화면 정상 여부?", mp_always_invoke_flag=False),
        )
        assert verdict.mp_status == ORACLE_STATUS.PASS
        assert verdict.mp_decided_tier == ORACLE_TIER.TIER_1_SENSOR
        assert verdict.mp_ai_review_payload is None


def test_tier2_roi_color_and_golden_similarity() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        png_bytes = _make_sample_png_((72, 224, 180))
        golden_path = tmp_dir / "golden.png"
        golden_path.write_bytes(png_bytes)

        engine = oracle_engine_t(evidence_dir=tmp_dir)
        verdict = engine.oracle_Evaluate(
            case_id="TC_UNIT_T2",
            step_payload={"send_input_ok": True},
            image_bytes_list=[png_bytes],
            tier1=tier1_expectation_t(mp_require_process_alive_flag=False),
            tier2=tier2_roi_expectation_t(
                mp_roi_rel_box=(0.1, 0.1, 0.9, 0.9),
                mp_golden_image_path=str(golden_path),
                mp_min_similarity_ratio=0.99,
                mp_expected_rgb_color=(72, 224, 180),
                mp_min_color_coverage_ratio=0.90,
            ),
        )
        assert verdict.mp_status == ORACLE_STATUS.PASS
        assert verdict.mp_decided_tier == ORACLE_TIER.TIER_2_VISION
        assert verdict.mp_metrics["tier2_golden_similarity"] >= 0.99


def test_tier3_fallback_bundle_when_api_key_missing_and_report_atomic() -> None:
    prev_env_key = os.environ.pop("GEMINI_API_KEY", None)
    try:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            engine = oracle_engine_t(evidence_dir=tmp_dir)
            # 로컬 ai_oracle.json이 있더라도 단위 테스트 격리를 위해 키 미설정 분기를 강제 확인한다.
            engine.oracle_Resolve_gemini_config_ = staticmethod(lambda: (None, "gemini-2.5-flash"))  # type: ignore[method-assign]

            png_bytes = _make_sample_png_((255, 107, 107))
            verdict = engine.oracle_Evaluate(
                case_id="TC_UNIT_T3_FAIL",
                step_payload={"send_input_ok": True, "observation": {"target_window": {"process_alive": True, "is_hung": True}}},
                image_bytes_list=[png_bytes],
                tier1=tier1_expectation_t(),
                tier3=tier3_ai_expectation_t(mp_question="프리징 또는 오류 팝업 원인을 분석해 주세요."),
            )
            assert verdict.mp_status == ORACLE_STATUS.NEEDS_AI_REVIEW
            assert verdict.mp_decided_tier == ORACLE_TIER.TIER_3_AI_VLM
            assert len(verdict.mp_evidence_paths) == 1
            assert Path(verdict.mp_evidence_paths[0]).is_file()
            assert verdict.mp_ai_review_payload is not None

            reporter = report_builder_t("UNIT_SUITE", report_dir=tmp_dir)
            reporter.report_Add_case("TC_UNIT_T3_FAIL", "Tier3 Fallback Test", 123, verdict)
            json_path, md_path = reporter.report_Save_atomic()
            assert json_path.is_file()
            assert md_path.is_file()
            saved = json.loads(json_path.read_text(encoding="utf-8"))
            assert saved["summary"]["needs_ai_review"] == 1
    finally:
        if prev_env_key is not None:
            os.environ["GEMINI_API_KEY"] = prev_env_key


if __name__ == "__main__":
    test_tier1_pass_without_calling_tier3()
    test_tier2_roi_color_and_golden_similarity()
    test_tier3_fallback_bundle_when_api_key_missing_and_report_atomic()
    print("ALL_PYTHON_ORACLE_UNIT_TESTS_PASSED")

