import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def test_project_structure_exists() -> None:
    expected_paths = [
        ROOT / "app.py",
        ROOT / "README.md",
        ROOT / "requirements.txt",
        ROOT / "modules" / "product_analysis",
        ROOT / "modules" / "pattern_matching",
        ROOT / "modules" / "script_generation",
        ROOT / "modules" / "storyboard",
        ROOT / "modules" / "shot_decision",
        ROOT / "knowledge" / "patterns",
        ROOT / "knowledge" / "hooks",
        ROOT / "providers",
        ROOT / "schemas" / "product.schema.json",
        ROOT / "schemas" / "pattern.schema.json",
        ROOT / "schemas" / "script.schema.json",
        ROOT / "schemas" / "storyboard.schema.json",
        ROOT / "schemas" / "shot.schema.json",
    ]

    for path in expected_paths:
        assert path.exists(), f"Missing expected path: {path}"


def test_app_starts() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "app.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout.strip() == "Video Decision Engine V0.1 Started"


def test_schema_templates_are_valid_json() -> None:
    schema_files = [
        ROOT / "schemas" / "product.schema.json",
        ROOT / "schemas" / "pattern.schema.json",
        ROOT / "schemas" / "script.schema.json",
        ROOT / "schemas" / "storyboard.schema.json",
        ROOT / "schemas" / "shot.schema.json",
    ]

    for schema_file in schema_files:
        data = json.loads(schema_file.read_text())
        assert data["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        assert data["type"] == "object"
