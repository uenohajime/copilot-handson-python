"""
TODO アプリケーションの CLI インターフェース
"""

import sys
from .storage import TodoStorage
from .models import Priority


class TodoCLI:
    """CLI インターフェース"""
    
    def __init__(self):
        self.storage = TodoStorage()
    
    def list_todos(self):
        """すべての TODO を表示"""
        todos = self.storage.get_all()
        if not todos:
            print("TODO がありません")
            return
        
        for todo in todos:
            status = "✓" if todo.completed else " "
            print(f"[{status}] {todo.id}. {todo.title} ({todo.priority.value})")
    
    def add_todo(self, title: str, priority: str = "medium"):
        """TODO を追加"""
        try:
            priority_enum = Priority(priority)
            todo = self.storage.add(title, priority_enum)
            print(f"TODO を追加しました: {todo.title}")
        except ValueError as e:
            print(f"エラー: {e}")
    
    def delete_todo(self, todo_id: int):
        """TODO を削除"""
        if self.storage.delete(todo_id):
            print(f"TODO {todo_id} を削除しました")
        else:
            print(f"TODO {todo_id} が見つかりません")
    
    def run(self, args: list):
        """CLI コマンドを実行"""
        if len(args) == 0 or args[0] == "list":
            self.list_todos()
        elif args[0] == "add" and len(args) >= 2:
            priority = args[2] if len(args) > 2 else "medium"
            self.add_todo(args[1], priority)
        elif args[0] == "delete" and len(args) >= 2:
            try:
                self.delete_todo(int(args[1]))
            except ValueError:
                print("エラー: 無効な ID です")
        else:
            print("使用法: python main.py [list|add <title> [priority]|delete <id>]")
