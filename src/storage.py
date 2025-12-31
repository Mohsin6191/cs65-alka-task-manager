import json
from pathlib import Path
from typing import Any, List, Dict


def load_tasks(file_path: str) -> List[Dict[str, Any]]:
    """Load tasks from a JSON file. Returns [] if file missing/empty/corrupt."""
    path = Path(file_path)

    if not path.exists():
        return []

    try:
        content = path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(file_path: str, tasks: List[Dict[str, Any]]) -> None:
    """Save tasks to a JSON file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
