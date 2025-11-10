"""
TODO ストレージ管理
"""

import json
from pathlib import Path
from typing import List, Optional
from .models import Todo, Priority


class TodoStorage:
    """TODO データの永続化を管理するクラス"""
    
    def __init__(self, storage_file: str = "todos.json"):
        self.storage_file = Path(storage_file)
        self._ensure_storage_exists()
    
    def _ensure_storage_exists(self) -> None:
        if not self.storage_file.exists():
            self._save_todos([])
    
    def _save_todos(self, todos: List[Todo]) -> None:
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            data = [todo.to_dict() for todo in todos]
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def _load_todos(self) -> List[Todo]:
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Todo.from_dict(item) for item in data]
        except FileNotFoundError:
            return []
    
    def get_all(self) -> List[Todo]:
        return self._load_todos()
    
    def add(self, title: str, priority: Priority = Priority.MEDIUM) -> Todo:
        todos = self._load_todos()
        new_id = max([t.id for t in todos], default=0) + 1
        new_todo = Todo(id=new_id, title=title, priority=priority)
        todos.append(new_todo)
        self._save_todos(todos)
        return new_todo
    
    def delete(self, todo_id: int) -> bool:
        todos = self._load_todos()
        initial_length = len(todos)
        todos = [t for t in todos if t.id != todo_id]
        if len(todos) < initial_length:
            self._save_todos(todos)
            return True
        return False
