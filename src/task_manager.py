from typing import Any, Dict, List, Optional


def _next_id(tasks: List[Dict[str, Any]]) -> int:
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1


def add_task(tasks: List[Dict[str, Any]], title: str, description: str = "") -> Dict[str, Any]:
    task = {
        "id": _next_id(tasks),
        "title": title.strip(),
        "description": description.strip(),
        "completed": False,
    }
    tasks.append(task)
    return task


def list_tasks(tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return tasks


def find_task(tasks: List[Dict[str, Any]], task_id: int) -> Optional[Dict[str, Any]]:
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def mark_completed(tasks: List[Dict[str, Any]], task_id: int) -> bool:
    task = find_task(tasks, task_id)
    if not task:
        return False
    task["completed"] = True
    return True


def delete_task(tasks: List[Dict[str, Any]], task_id: int) -> bool:
    task = find_task(tasks, task_id)
    if not task:
        return False
    tasks.remove(task)
    return True
