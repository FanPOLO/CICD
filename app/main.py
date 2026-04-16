from fastapi import FastAPI
from app.config import settings

app = FastAPI(
    title="Todo API",
    debug=settings.DEBUG,
    docs_url="/docs" if settings.DEBUG else None  # 正式環境關閉文件
)

todos = []  # 簡化版，實際會用資料庫

@app.get("/")
def root():
    return {"env": settings.APP_ENV, "status": "ok"}

@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def create_todo(title: str):
    todo = {"id": len(todos) + 1, "title": title, "done": False}
    todos.append(todo)
    return todo