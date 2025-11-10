"""
タスクデータとビジネスロジック（メモリ内でデータ管理）
"""

from datetime import datetime
from typing import List, Optional

# メモリ内でタスクを管理するグローバル変数
tasks: List[dict] = []
next_id: int = 1


def get_all_tasks() -> List[dict]:
    """すべてのタスクを返す"""
    return tasks


def get_task_by_id(task_id: int) -> Optional[dict]:
    """指定IDのタスクを返す"""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def create_task(task_data: dict) -> dict:
    """新しいタスクを作成"""
    global next_id
    
    new_task = {
        "id": next_id,
        "title": task_data.get("title", ""),
        "description": task_data.get("description", ""),
        "completed": False,
        "priority": task_data.get("priority", "medium"),
        "created_at": datetime.now().isoformat()
    }
    
    tasks.append(new_task)
    next_id += 1
    return new_task


def update_task(task_id: int, task_data: dict) -> Optional[dict]:
    """タスクを更新"""
    task = get_task_by_id(task_id)
    if not task:
        return None
    
    task["title"] = task_data.get("title", task["title"])
    task["description"] = task_data.get("description", task["description"])
    task["priority"] = task_data.get("priority", task["priority"])
    task["completed"] = task_data.get("completed", task["completed"])
    
    return task


def delete_task(task_id: int) -> bool:
    """タスクを削除"""
    global tasks
    initial_length = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    return len(tasks) < initial_length
