import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import serve  # noqa: E402
import validate  # noqa: E402


def test_config_files_valid_json() -> None:
    for rel in ("config/default.json", "config/encode.json", "config/voices.json", "inputs.json"):
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        assert isinstance(data, dict)


def test_serve_mime_types() -> None:
    assert serve.Handler.extensions_map[".weba"] == "audio/webm"
    assert serve.Handler.extensions_map[".json"] == "application/json; charset=utf-8"


def test_validate_missing_registry(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(sys, "argv", ["validate.py", str(tmp_path)])
    assert validate.main() == 1
