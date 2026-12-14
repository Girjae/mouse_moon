"""Mouse Moon Python 자동 테스트 실행 결과(JSON + Markdown)를 원자적으로 저장한다."""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .oracle import ORACLE_STATUS, oracle_verdict_t


@dataclass
class test_case_report_t:
    mp_case_id: str
    mp_name: str
    mp_status: str
    mp_decided_tier: str
    mp_elapsed_ms: int
    mp_reasons: list[str] = field(default_factory=list)
    mp_metrics: dict[str, Any] = field(default_factory=dict)
    mp_evidence_paths: list[str] = field(default_factory=list)
    mp_ai_review_payload: dict[str, Any] | None = None


class report_builder_t:
    """실행된 테스트 케이스 결과를 모아 JSON 및 Markdown 리포트로 원자적 기록한다."""

    def __init__(self, suite_name: str, report_dir: Path | None = None) -> None:
        self.my_suite_name: str = suite_name
        self.my_report_dir: Path = report_dir or self.report_Resolve_default_dir_()
        self.my_started_utc: str = datetime.now(timezone.utc).isoformat()
        self.my_case_list: list[test_case_report_t] = []

    @staticmethod
    def report_Resolve_default_dir_() -> Path:
        env_dir = os.environ.get("MOUSE_MOON_REPORT_DIR", "").strip()
        if env_dir:
            return Path(env_dir)
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        if local_app_data:
            return Path(local_app_data) / "MouseMoon" / "test_reports"
        return Path.cwd() / "test_reports"

    def report_Add_case(
        self,
        case_id: str,
        name: str,
        elapsed_ms: int,
        verdict: oracle_verdict_t,
    ) -> None:
        self.my_case_list.append(
            test_case_report_t(
                mp_case_id=case_id,
                mp_name=name,
                mp_status=verdict.mp_status.value,
                mp_decided_tier=verdict.mp_decided_tier.value,
                mp_elapsed_ms=elapsed_ms,
                mp_reasons=list(verdict.mp_reasons),
                mp_metrics=dict(verdict.mp_metrics),
                mp_evidence_paths=list(verdict.mp_evidence_paths),
                mp_ai_review_payload=verdict.mp_ai_review_payload,
            )
        )

    def report_Save_atomic(self) -> tuple[Path, Path]:
        self.my_report_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_suite = "".join(ch if (ch.isalnum() or ch in "-_") else "_" for ch in self.my_suite_name)

        json_path = self.my_report_dir / f"{safe_suite}_{stamp}.json"
        md_path = self.my_report_dir / f"{safe_suite}_{stamp}.md"

        pass_count = sum(1 for c in self.my_case_list if c.mp_status == ORACLE_STATUS.PASS.value)
        fail_count = sum(1 for c in self.my_case_list if c.mp_status == ORACLE_STATUS.FAIL.value)
        review_count = sum(1 for c in self.my_case_list if c.mp_status == ORACLE_STATUS.NEEDS_AI_REVIEW.value)

        json_payload = {
            "suite_name": self.my_suite_name,
            "started_utc": self.my_started_utc,
            "finished_utc": datetime.now(timezone.utc).isoformat(),
            "summary": {
                "total": len(self.my_case_list),
                "pass": pass_count,
                "fail": fail_count,
                "needs_ai_review": review_count,
            },
            "cases": [asdict(c) for c in self.my_case_list],
        }
        self.report_Write_text_atomic_(json_path, json.dumps(json_payload, ensure_ascii=False, indent=2))

        md_lines = [
            f"# Mouse Moon Auto-Test Report — {self.my_suite_name}",
            "",
            f"- **Total**: {len(self.my_case_list)} | **PASS**: {pass_count} | **FAIL**: {fail_count} | **NEEDS_AI_REVIEW**: {review_count}",
            "",
            "| Case ID | Name | Status | Tier | Elapsed | Reasons | Evidence |",
            "| :--- | :--- | :--- | :--- | ---: | :--- | :--- |",
        ]
        for c in self.my_case_list:
            reason_summary = "; ".join(c.mp_reasons).replace("|", "/")
            ev_summary = ", ".join(Path(p).name for p in c.mp_evidence_paths) if c.mp_evidence_paths else "-"
            md_lines.append(
                f"| `{c.mp_case_id}` | {c.mp_name} | **{c.mp_status}** | `{c.mp_decided_tier}` | {c.mp_elapsed_ms} ms | {reason_summary} | {ev_summary} |"
            )

        self.report_Write_text_atomic_(md_path, "\n".join(md_lines) + "\n")
        return json_path, md_path

    @staticmethod
    def report_Write_text_atomic_(target_path: Path, content: str) -> None:
        temp_path = target_path.with_suffix(target_path.suffix + ".tmp")
        temp_path.write_text(content, encoding="utf-8")
        os.replace(temp_path, target_path)

