# Mouse Moon Python Auto-Test Runner (`ai_client/python_runner`)

AI 클라이언트가 테스트 스크립트를 작성·유지보수하고, 실행은 Python이 Mouse Moon MCP 서버(`127.0.0.1:47891`)를 직접 호출해 초고속으로 수행하며, 판정은 **Tier 1 → Tier 2 → Tier 3** 계층형 오라클로 처리하는 러너 SDK입니다.

---

## 1. 사전 준비

1. Mouse Moon을 실행하고 시스템 트레이에서 **`MCP Server: ON`**을 켭니다.
   - 실행 시 `%LocalAppData%\MouseMoon\mcp_runtime.json`이 자동 생성되며 `mouse_moon_client_t`가 이 파일을 자동으로 읽습니다.
2. Python 3.10+ 환경 (`Pillow` 설치 시 Tier 2 로컬 비전 오라클 활성, `pytest` 선택).

---

## 2. `GEMINI_API_KEY` 안전 관리 (GitHub 유출 방지)

**절대로 `GEMINI_API_KEY`를 프로젝트 폴더나 `ai_client/` 내부에 저장하지 마세요.**  
`oracle_engine_t`는 아래 두 곳(저장소 외부)에서만 키를 읽습니다.

### 방법 A. Windows 사용자 환경변수 설정 *(권장)*
PowerShell에서 1회 설정 (새 터미널부터 자동 적용):
```powershell
[Environment]::SetEnvironmentVariable("GEMINI_API_KEY", "여기에_본인_API_키", "User")
```

### 방법 B. 로컬 전용 시크릿 파일 (`%LocalAppData%\MouseMoon\ai_oracle.json`)
`mcp_config.json`과 같은 `%LocalAppData%\MouseMoon\` 폴더에 아래 내용으로 생성하면 프로젝트/GitHub과 완전히 격리됩니다.
```json
{
  "gemini_api_key": "여기에_본인_API_키",
  "gemini_model": "gemini-2.5-flash"
}
```

### API 키가 없는 경우 (폐쇄망 / Antigravity 위임 모드)
- `GEMINI_API_KEY`가 없어도 Tier 1과 Tier 2는 **100% 오프라인·0원**으로 정상 동작합니다.
- Tier 3 판정이 필요한 경우, 실패/검토 증적 PNG와 질문 JSON을 `%LocalAppData%\MouseMoon\test_reports\`에 저장하고 상태를 **`NEEDS_AI_REVIEW`**로 기록합니다. 이후 AI 클라이언트가 해당 리포트와 PNG만 확인해 최종 PASS/FAIL을 확정할 수 있습니다.

---

## 3. 실행 방법

```powershell
# pytest 없이도 바로 실행 가능 (mouse_moon_sandbox 실행 상태에서)
python ai_client\python_runner\tests\test_sandbox_e2e.py

# pytest가 설치된 경우
pytest -v ai_client\python_runner\tests\test_sandbox_e2e.py
```

리포트 및 증적 PNG는 기본적으로 `%LocalAppData%\MouseMoon\test_reports\`에 저장됩니다(`MOUSE_MOON_REPORT_DIR` 환경변수로 변경 가능).

