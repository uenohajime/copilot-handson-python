// タスク管理アプリケーションの JavaScript

let currentFilter = 'all';

// ページロード時にタスクを読み込む
document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
    setupEventListeners();
});

// イベントリスナーの設定
function setupEventListeners() {
    // タスク追加フォーム
    document.getElementById('addTaskForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await addTask();
    });
    
    // フィルターボタン
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            currentFilter = e.target.dataset.filter;
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            e.target.classList.add('active');
            loadTasks();
        });
    });
}

// タスクを読み込む
async function loadTasks() {
    try {
        let url = '/api/tasks';
        if (currentFilter === 'active') {
            url += '?completed=false';
        } else if (currentFilter === 'completed') {
            url += '?completed=true';
        }
        
        const response = await fetch(url);
        const data = await response.json();
        displayTasks(data.tasks);
    } catch (error) {
        console.error('タスクの読み込みエラー:', error);
    }
}

// タスクを表示
function displayTasks(tasks) {
    const tasksList = document.getElementById('tasksList');
    
    if (tasks.length === 0) {
        tasksList.innerHTML = '<p style="text-align: center; color: #999;">タスクがありません</p>';
        return;
    }
    
    tasksList.innerHTML = tasks.map(task => `
        <div class="task-card ${task.completed ? 'completed' : ''} priority-${task.priority}">
            <div class="task-info ${task.completed ? 'task-completed' : ''}">
                <div class="task-title">${escapeHtml(task.title)}</div>
                <div class="task-description">${escapeHtml(task.description)}</div>
                <div class="task-meta">優先度: ${task.priority}</div>
            </div>
            <div class="task-actions">
                <button onclick="toggleComplete(${task.id})">
                    ${task.completed ? '未完了に戻す' : '完了'}
                </button>
                <button class="delete-btn" onclick="deleteTask(${task.id})">削除</button>
            </div>
        </div>
    `).join('');
}

// タスクを追加
async function addTask() {
    const title = document.getElementById('taskTitle').value;
    const description = document.getElementById('taskDescription').value;
    const priority = document.getElementById('taskPriority').value;
    
    try {
        const response = await fetch('/api/tasks', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ title, description, priority }),
        });
        
        if (response.ok) {
            document.getElementById('addTaskForm').reset();
            loadTasks();
        }
    } catch (error) {
        console.error('タスクの追加エラー:', error);
    }
}

// タスクの完了状態を切り替え
async function toggleComplete(taskId) {
    try {
        const response = await fetch(`/api/tasks/${taskId}/complete`, {
            method: 'PATCH',
        });
        
        if (response.ok) {
            loadTasks();
        }
    } catch (error) {
        console.error('タスクの更新エラー:', error);
    }
}

// タスクを削除
async function deleteTask(taskId) {
    if (!confirm('このタスクを削除しますか？')) {
        return;
    }
    
    try {
        const response = await fetch(`/api/tasks/${taskId}`, {
            method: 'DELETE',
        });
        
        if (response.ok) {
            loadTasks();
        }
    } catch (error) {
        console.error('タスクの削除エラー:', error);
    }
}

// HTMLエスケープ
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
