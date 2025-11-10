"""
TODO データモデル

TODO アイテムのデータ構造を定義します。
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from enum import Enum


class Priority(str, Enum):
    """TODO の優先度"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Todo:
    """TODO アイテムを表すクラス"""
    id: int
    title: str
    completed: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    priority: Priority = Priority.MEDIUM
    description: Optional[str] = None
    
    def to_dict(self) -> dict:
        """TODO を辞書形式に変換"""
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "created_at": self.created_at,
            "priority": self.priority.value,
            "description": self.description
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Todo":
        """辞書から TODO オブジェクトを作成"""
        return cls(
            id=data["id"],
            title=data["title"],
            completed=data.get("completed", False),
            created_at=data.get("created_at", datetime.now().isoformat()),
            priority=Priority(data.get("priority", "medium")),
            description=data.get("description")
        )
