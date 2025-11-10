"""
メインアプリケーション（API エンドポイント、静的ファイル提供）
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import tasks as task_module

app = FastAPI(title="タスク管理 Web アプリケーション")

# CORS 設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静的ファイルとテンプレートの設定
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
templates = Jinja2Templates(directory="frontend/templates")


# Pydantic モデル
class TaskCreate(BaseModel):
    title: str
    description: str = ""
    priority: str = "medium"


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    completed: Optional[bool] = None


@app.get("/")
async def read_root(request: Request):
    """ルートパス"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/tasks")
async def get_tasks(completed: Optional[bool] = None):
    """すべてのタスクを取得"""
    all_tasks = task_module.get_all_tasks()
    if completed is not None:
        all_tasks = [t for t in all_tasks if t["completed"] == completed]
    return {"tasks": all_tasks}


@app.get("/api/tasks/{task_id}")
async def get_task(task_id: int):
    """特定のタスクを取得"""
    task = task_module.get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/api/tasks")
async def create_task(task: TaskCreate):
    """新しいタスクを作成"""
    task_data = task.dict()
    new_task = task_module.create_task(task_data)
    return new_task


@app.put("/api/tasks/{task_id}")
async def update_task(task_id: int, task: TaskUpdate):
    """タスクを更新"""
    task_data = task.dict(exclude_unset=True)
    updated_task = task_module.update_task(task_id, task_data)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task


@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: int):
    """タスクを削除"""
    if not task_module.delete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}


@app.patch("/api/tasks/{task_id}/complete")
async def toggle_complete(task_id: int):
    """タスクの完了状態を切り替え"""
    task = task_module.get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task["completed"] = not task["completed"]
    return task
