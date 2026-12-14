"""Mouse Moon 자동 테스트용 3단계 계층형 오라클 엔진(Tier 1 센서 -> Tier 2 로컬 비전 -> Tier 3 AI VLM/리뷰 번들)이다."""

from __future__ import annotations

import base64
import io
import json
import math
import os
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore[assignment]


class ORACLE_STATUS(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    NEEDS_AI_REVIEW = "NEEDS_AI_REVIEW"
    ABORTED = "ABORTED"


class ORACLE_TIER(str, Enum):
    TIER_1_SENSOR = "TIER_1_SENSOR"
    TIER_2_VISION = "TIER_2_VISION"
    TIER_3_AI_VLM = "TIER_3_AI_VLM"


@dataclass
class tier1_expectation_t:
    """Tier 1 결정적 센서 판정 기준을 정의한다."""

    mp_require_send_input_ok_flag: bool = True
    mp_require_process_alive_flag: bool = True
    mp_forbid_hung_flag: bool = True
    mp_forbid_unexpected_dialogs_flag: bool = True
    mp_allowed_new_dialog_titles: list[str] = field(default_factory=list)
    mp_min_diff_ratio: float | None = None
    mp_max_diff_ratio: float | None = None
    mp_expected_title_substrings: list[str] = field(default_factory=list)
    mp_expected_clipboard_substrings: list[str] = field(default_factory=list)
    mp_forbidden_clipboard_substrings: list[str] = field(default_factory=list)


@dataclass
class tier2_roi_expectation_t:
    """Tier 2 로컬 비전(골든 이미지 유사도·특정 ROI 대표 색상) 판정 기준을 정의한다."""

    mp_roi_rel_box: tuple[float, float, float, float]  # (x1, y1, x2, y2) in 0.0~1.0
    mp_golden_image_path: str | None = None
    mp_min_similarity_ratio: float = 0.92
    mp_expected_rgb_color: tuple[int, int, int] | None = None
    mp_color_tolerance_rgb: int = 45
    mp_min_color_coverage_ratio: float = 0.05


@dataclass
class tier3_ai_expectation_t:
    """Tier 3 AI(VLM) 시각 판정 및 실패 원인 분석 기준을 정의한다."""

    mp_question: str
    mp_always_invoke_flag: bool = False
    mp_escalate_on_fail_flag: bool = True


@dataclass
class oracle_verdict_t:
    """계층형 오라클의 최종 판정 결과와 증적을 담는다."""

    mp_status: ORACLE_STATUS
    mp_decided_tier: ORACLE_TIER
    mp_reasons: list[str] = field(default_factory=list)
    mp_metrics: dict[str, Any] = field(default_factory=dict)
    mp_evidence_paths: list[str] = field(default_factory=list)
    mp_ai_review_payload: dict[str, Any] | None = None


class oracle_engine_t:
    """Tier 1 -> Tier 2 -> Tier 3 순서로 오라클 판정을 수행하고 필요 시에만 AI로 에스컬레이션한다."""

    DEFAULT_GEMINI_MODEL = "gemini-2.5-flash"

    def __init__(self, evidence_dir: Path | None = None) -> None:
        self.my_evidence_dir: Path = evidence_dir or self.oracle_Resolve_default_evidence_dir_()

    @staticmethod
    def oracle_Resolve_default_evidence_dir_() -> Path:
        env_dir = os.environ.get("MOUSE_MOON_REPORT_DIR", "").strip()
        if env_dir:
            return Path(env_dir)
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if local_app_data:
            return Path(local_app_data) / "MouseMoon" / "test_reports"
        return Path.cwd() / "test_reports"

    @staticmethod
    def oracle_Resolve_gemini_config_() -> tuple[str | None, str]:
        # API 키는 GitHub 저장소 외부(환경변수 또는 %LocalAppData%\MouseMoon\ai_oracle.json)에서만 읽는다.
        env_key = os.environ.get("GEMINI_API_KEY", "").strip()
        env_model = os.environ.get("GEMINI_ORACLE_MODEL", "").strip()
        if env_key:
            return env_key, (env_model or oracle_engine_t.DEFAULT_GEMINI_MODEL)

        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if local_app_data:
            secret_path = Path(local_app_data) / "MouseMoon" / "ai_oracle.json"
            if secret_path.is_file():
                try:
                    raw = json.loads(secret_path.read_text(encoding="utf-8"))
                    file_key = str(raw.get("gemini_api_key") or "").strip()
                    file_model = str(raw.get("gemini_model") or "").strip()
                    if file_key:
                        return file_key, (file_model or env_model or oracle_engine_t.DEFAULT_GEMINI_MODEL)
                except Exception as ex:
                    raise RuntimeError(f"로컬 시크릿 파일('{secret_path}') 파싱 실패: {ex}") from ex

        return None, (env_model or oracle_engine_t.DEFAULT_GEMINI_MODEL)

    def oracle_Evaluate(
        self,
        case_id: str,
        step_payload: dict[str, Any],
        image_bytes_list: list[bytes] | None = None,
        clipboard_text: str | None = None,
        tier1: tier1_expectation_t | None = None,
        tier2: tier2_roi_expectation_t | None = None,
        tier3: tier3_ai_expectation_t | None = None,
        save_evidence_on_pass_flag: bool = False,
    ) -> oracle_verdict_t:
        """Tier 1 -> Tier 2 -> Tier 3 순서로 판정하고 실패/검토 시 증적 PNG를 원자적으로 저장한다."""
        reasons: list[str] = []
        metrics: dict[str, Any] = {}
        failures: list[str] = []
        decided_tier = ORACLE_TIER.TIER_1_SENSOR

        # 1. Tier 1: 결정적 센서 오라클 (0ms, 비용 0원)
        if tier1 is not None:
            t1_failures, t1_reasons, t1_metrics = self.oracle_Evaluate_tier1_(
                step_payload,
                clipboard_text,
                tier1,
            )
            failures.extend(t1_failures)
            reasons.extend(t1_reasons)
            metrics.update(t1_metrics)

        # 2. Tier 2: 로컬 비전 오라클 (Tier 1 통과 시 또는 추가 시각 검증 요청 시)
        primary_png = image_bytes_list[0] if image_bytes_list else None
        if tier2 is not None and not failures:
            decided_tier = ORACLE_TIER.TIER_2_VISION
            t2_failures, t2_reasons, t2_metrics = self.oracle_Evaluate_tier2_(primary_png, tier2)
            failures.extend(t2_failures)
            reasons.extend(t2_reasons)
            metrics.update(t2_metrics)

        status = ORACLE_STATUS.FAIL if failures else ORACLE_STATUS.PASS
        if failures:
            reasons.extend(failures)

        # 실패·검토 대상이거나 통과 증적 저장 옵션이 켜진 경우 PNG를 저장한다.
        should_invoke_tier3_flag = (
            tier3 is not None
            and (tier3.mp_always_invoke_flag or (status == ORACLE_STATUS.FAIL and tier3.mp_escalate_on_fail_flag))
        )

        evidence_paths: list[str] = []
        if primary_png and (status == ORACLE_STATUS.FAIL or should_invoke_tier3_flag or save_evidence_on_pass_flag):
            saved = self.oracle_Save_evidence_png_atomic_(case_id, primary_png)
            evidence_paths.append(str(saved))

        # 3. Tier 3: AI(VLM) 에스컬레이션 (API 키 있으면 직접 판정, 없으면 NEEDS_AI_REVIEW 번들 생성)
        ai_review_payload: dict[str, Any] | None = None
        if should_invoke_tier3_flag and tier3 is not None:
            decided_tier = ORACLE_TIER.TIER_3_AI_VLM
            status, ai_reason, ai_review_payload = self.oracle_Escalate_tier3_(
                case_id=case_id,
                question=tier3.mp_question,
                prior_status=status,
                prior_reasons=reasons,
                metrics=metrics,
                primary_png=primary_png,
                evidence_paths=evidence_paths,
            )
            reasons.append(ai_reason)

        return oracle_verdict_t(
            mp_status=status,
            mp_decided_tier=decided_tier,
            mp_reasons=reasons,
            mp_metrics=metrics,
            mp_evidence_paths=evidence_paths,
            mp_ai_review_payload=ai_review_payload,
        )

    def oracle_Evaluate_tier1_(
        self,
        payload: dict[str, Any],
        clipboard_text: str | None,
        expect: tier1_expectation_t,
    ) -> tuple[list[str], list[str], dict[str, Any]]:
        failures: list[str] = []
        reasons: list[str] = []
        metrics: dict[str, Any] = {}

        # 단일 스텝 또는 체크포인트 연속 스텝의 send_input_ok를 모두 검사한다.
        if expect.mp_require_send_input_ok_flag:
            executed_steps = payload.get("executed_steps")
            if isinstance(executed_steps, list) and executed_steps:
                bad_steps = [s for s in executed_steps if s.get("send_input_ok") is False]
                metrics["executed_step_count"] = len(executed_steps)
                if bad_steps:
                    failures.append(f"Tier1 FAIL: send_input_ok=False 스텝 {len(bad_steps)}건 (UIPI 권한 차단 의심)")
                else:
                    reasons.append(f"Tier1 OK: executed_steps={len(executed_steps)} 모두 send_input_ok=True")
            elif "send_input_ok" in payload:
                ok_flag = bool(payload.get("send_input_ok"))
                metrics["send_input_ok"] = ok_flag
                if not ok_flag:
                    failures.append("Tier1 FAIL: send_input_ok=False (UIPI 권한 차단 의심)")
                else:
                    reasons.append("Tier1 OK: send_input_ok=True")

        obs = payload.get("observation") if isinstance(payload.get("observation"), dict) else payload
        target_win = obs.get("target_window") if isinstance(obs, dict) else None
        if isinstance(target_win, dict):
            alive_flag = bool(target_win.get("process_alive", False))
            hung_flag = bool(target_win.get("is_hung", False))
            title_text = str(target_win.get("title") or "")
            metrics["process_alive"] = alive_flag
            metrics["is_hung"] = hung_flag
            metrics["window_title"] = title_text

            if expect.mp_require_process_alive_flag and not alive_flag:
                failures.append("Tier1 FAIL: 대상 프로세스가 종료(크래시)되었다 (process_alive=False)")
            if expect.mp_forbid_hung_flag and hung_flag:
                failures.append("Tier1 FAIL: 대상 창이 응답 없음 상태이다 (is_hung=True)")

            for sub in expect.mp_expected_title_substrings:
                if sub not in title_text:
                    failures.append(f"Tier1 FAIL: 창 제목에 '{sub}'가 없다 (actual='{title_text}')")

        # 신규 창/팝업 검사
        new_windows = obs.get("new_windows") if isinstance(obs, dict) else None
        if isinstance(new_windows, list):
            new_titles = [str(w.get("title") or "") for w in new_windows if isinstance(w, dict)]
            metrics["new_window_titles"] = new_titles
            if expect.mp_forbid_unexpected_dialogs_flag and new_titles:
                unexpected = [
                    t for t in new_titles
                    if not any(allowed.lower() in t.lower() for allowed in expect.mp_allowed_new_dialog_titles)
                ]
                if unexpected:
                    failures.append(f"Tier1 FAIL: 예상치 못한 신규 창 출현: {unexpected}")

        # 픽셀 diff_ratio 범위 검사
        diff_obj = obs.get("diff") if isinstance(obs, dict) else None
        if isinstance(diff_obj, dict) and diff_obj.get("compared_flag"):
            diff_ratio = float(diff_obj.get("diff_ratio", 0.0))
            if math.isnan(diff_ratio) or math.isinf(diff_ratio):
                failures.append(f"Tier1 FAIL: 유효하지 않은 diff_ratio 값({diff_ratio})")
            else:
                metrics["diff_ratio"] = round(diff_ratio, 6)
                if expect.mp_min_diff_ratio is not None and diff_ratio < expect.mp_min_diff_ratio:
                    failures.append(
                        f"Tier1 FAIL: 화면 변화량 부족 diff_ratio={diff_ratio:.5f} < min={expect.mp_min_diff_ratio:.5f}"
                    )
                if expect.mp_max_diff_ratio is not None and diff_ratio > expect.mp_max_diff_ratio:
                    failures.append(
                        f"Tier1 FAIL: 화면 변화량 초과 diff_ratio={diff_ratio:.5f} > max={expect.mp_max_diff_ratio:.5f}"
                    )

        # 클립보드 텍스트 검사
        if expect.mp_expected_clipboard_substrings or expect.mp_forbidden_clipboard_substrings:
            actual_clip = clipboard_text or ""
            metrics["clipboard_length"] = len(actual_clip)
            for req in expect.mp_expected_clipboard_substrings:
                if req not in actual_clip:
                    failures.append(f"Tier1 FAIL: 클립보드에 기대 문자열 '{req}'가 없다 (actual='{actual_clip[:120]}')")
            for forb in expect.mp_forbidden_clipboard_substrings:
                if forb in actual_clip:
                    failures.append(f"Tier1 FAIL: 클립보드에 금지 문자열 '{forb}'가 포함되었다")
            if not failures and expect.mp_expected_clipboard_substrings:
                reasons.append(f"Tier1 OK: 클립보드 기대 패턴 {len(expect.mp_expected_clipboard_substrings)}건 일치")

        return failures, reasons, metrics

    def oracle_Evaluate_tier2_(
        self,
        primary_png: bytes | None,
        expect: tier2_roi_expectation_t,
    ) -> tuple[list[str], list[str], dict[str, Any]]:
        failures: list[str] = []
        reasons: list[str] = []
        metrics: dict[str, Any] = {}

        if Image is None:
            return ["Tier2 FAIL: Pillow(PIL) 패키지가 설치되어 있지 않다."], reasons, metrics

        if not primary_png:
            return ["Tier2 FAIL: 로컬 비전 판정용 캡처 이미지가 비어 있다."], reasons, metrics

        x1, y1, x2, y2 = expect.mp_roi_rel_box
        if not (0.0 <= x1 < x2 <= 1.0) or not (0.0 <= y1 < y2 <= 1.0):
            return [f"Tier2 FAIL: 잘못된 ROI 상대 좌표 {expect.mp_roi_rel_box}"], reasons, metrics

        with Image.open(io.BytesIO(primary_png)) as full_img:
            rgb_img = full_img.convert("RGB")
            w, h = rgb_img.size
            crop_box = (int(round(x1 * w)), int(round(y1 * h)), int(round(x2 * w)), int(round(y2 * h)))
            roi_img = rgb_img.crop(crop_box)
            metrics["tier2_roi_size_px"] = [roi_img.width, roi_img.height]

            # 1) 특정 대표 색상(예: ROI 녹색 사각형, 상태 배지 색상) 커버리지 검사
            if expect.mp_expected_rgb_color is not None:
                tr, tg, tb = expect.mp_expected_rgb_color
                tol = max(0, expect.mp_color_tolerance_rgb)
                pixels = list(roi_img.getdata())
                total_px = max(1, len(pixels))
                matched = sum(
                    1
                    for (r, g, b) in pixels
                    if abs(r - tr) <= tol and abs(g - tg) <= tol and abs(b - tb) <= tol
                )
                coverage = matched / total_px
                metrics["tier2_color_coverage"] = round(coverage, 5)
                if coverage < expect.mp_min_color_coverage_ratio:
                    failures.append(
                        f"Tier2 FAIL: ROI 내 기대 색상 RGB{expect.mp_expected_rgb_color} 비율 부족 "
                        f"({coverage:.4f} < {expect.mp_min_color_coverage_ratio:.4f})"
                    )
                else:
                    reasons.append(f"Tier2 OK: ROI 색상 커버리지={coverage:.4f}")

            # 2) 골든 이미지 유사도 비교
            if expect.mp_golden_image_path:
                golden_path = Path(expect.mp_golden_image_path)
                if not golden_path.is_file():
                    failures.append(f"Tier2 FAIL: 골든 이미지 파일이 없다: {golden_path}")
                else:
                    with Image.open(golden_path) as golden_raw:
                        golden_rgb = golden_raw.convert("RGB").resize(roi_img.size)
                        roi_bytes = roi_img.tobytes()
                        golden_bytes = golden_rgb.tobytes()
                        channel_count = max(1, len(roi_bytes))
                        abs_diff_sum = sum(abs(a - b) for a, b in zip(roi_bytes, golden_bytes))
                        similarity = 1.0 - (abs_diff_sum / (255.0 * channel_count))
                        metrics["tier2_golden_similarity"] = round(similarity, 5)
                        if similarity < expect.mp_min_similarity_ratio:
                            failures.append(
                                f"Tier2 FAIL: 골든 ROI 유사도 부족 ({similarity:.4f} < {expect.mp_min_similarity_ratio:.4f})"
                            )
                        else:
                            reasons.append(f"Tier2 OK: 골든 ROI 유사도={similarity:.4f}")

        return failures, reasons, metrics

    def oracle_Escalate_tier3_(
        self,
        case_id: str,
        question: str,
        prior_status: ORACLE_STATUS,
        prior_reasons: list[str],
        metrics: dict[str, Any],
        primary_png: bytes | None,
        evidence_paths: list[str],
    ) -> tuple[ORACLE_STATUS, str, dict[str, Any] | None]:
        api_key, model_name = self.oracle_Resolve_gemini_config_()

        # API 키가 없으면 폐쇄망/AI 클라이언트 위임 모드로 전환해 증적 번들을 생성한다.
        if not api_key or primary_png is None:
            bundle = {
                "case_id": case_id,
                "question": question,
                "prior_status": prior_status.value,
                "prior_reasons": prior_reasons,
                "metrics": metrics,
                "evidence_paths": evidence_paths,
                "hint": "GEMINI_API_KEY가 설정되지 않아 AI 클라이언트 수동/후속 검토 번들로 기록되었다.",
            }
            return (
                ORACLE_STATUS.NEEDS_AI_REVIEW,
                f"Tier3 NEEDS_AI_REVIEW: API 키 미설정 — 증적({evidence_paths})을 AI 클라이언트가 검토해야 한다.",
                bundle,
            )

        # Gemini REST API를 표준 라이브러리로 직접 호출해 시각 오라클 최종 판정을 받는다.
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        prompt_text = (
            "당신은 Windows 데스크톱 자동 테스트의 Tier 3 시각 오라클 판정기입니다.\n"
            f"케이스 ID: {case_id}\n"
            f"이전 Tier 판정: {prior_status.value}\n"
            f"이전 근거: {json.dumps(prior_reasons, ensure_ascii=False)}\n"
            f"판정 질문: {question}\n\n"
            '반드시 JSON만 반환하세요: {"verdict": "PASS" 또는 "FAIL", "reason": "한국어 1~2문장 근거"}'
        )

        body = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt_text},
                        {
                            "inline_data": {
                                "mime_type": "image/png",
                                "data": base64.b64encode(primary_png).decode("ascii"),
                            }
                        },
                    ]
                }
            ],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1},
        }

        req = urllib.request.Request(
            url,
            data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=45.0) as resp:
                resp_json = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as ex:
            err_text = ex.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Tier3 Gemini API HTTP {ex.code} 오류: {err_text}") from ex
        except urllib.error.URLError as ex:
            raise RuntimeError(f"Tier3 Gemini API 연결 실패: {ex.reason}") from ex

        candidates = resp_json.get("candidates") or []
        raw_model_text = ""
        if candidates and isinstance(candidates[0], dict):
            parts = (candidates[0].get("content") or {}).get("parts") or []
            if parts and isinstance(parts[0], dict):
                raw_model_text = str(parts[0].get("text") or "").strip()

        parsed = json.loads(raw_model_text) if raw_model_text else {}
        verdict_str = str(parsed.get("verdict") or "FAIL").upper()
        ai_reason = str(parsed.get("reason") or "AI 응답 사유 누락")
        final_status = ORACLE_STATUS.PASS if verdict_str == "PASS" else ORACLE_STATUS.FAIL

        return final_status, f"Tier3 VLM({model_name}) {final_status.value}: {ai_reason}", {"model": model_name, **parsed}

    def oracle_Save_evidence_png_atomic_(self, case_id: str, png_bytes: bytes) -> Path:
        self.my_evidence_dir.mkdir(parents=True, exist_ok=True)
        safe_name = "".join(ch if (ch.isalnum() or ch in "-_") else "_" for ch in case_id)
        target_path = self.my_evidence_dir / f"{safe_name}_evidence.png"
        temp_path = self.my_evidence_dir / f"{safe_name}_evidence.png.tmp"

        temp_path.write_bytes(png_bytes)
        os.replace(temp_path, target_path)
        return target_path

