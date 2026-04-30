from fastapi import FastAPI, HTTPException  # 从 fastapi 导入 FastAPI 类和 HTTPException 异常类
from fastapi.middleware.cors import CORSMiddleware  # 👈 新增：导入 CORS 中间件
from pydantic import BaseModel  # 从 pydantic 导入 BaseModel 基类，用于定义数据模型
from rag_chain import rag_chat_instance  # 从 rag_chain 模块导入 RAGChat 类的实例
import vector_store  # 导入 vector_store 模块
from pathlib import Path
from fastapi.responses import FileResponse

app = FastAPI(title="RAG Chat API", version="1.0")  # 创建 FastAPI 应用实例
BASE_DIR = Path(__file__).resolve().parent

# 👈 新增：配置跨域资源共享 (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源。在生产环境中，建议替换为具体的前端域名，如 ["http://localhost:5500"]
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有 HTTP 方法 (GET, POST, OPTIONS 等)
    allow_headers=["*"],  # 允许所有请求头
)


class ChatRequest(BaseModel):  # 定义聊天请求的数据模型
    question: str


class ChatResponse(BaseModel):  # 定义聊天响应的数据模型
    answer: str
    sources: list


@app.get("/", response_class=FileResponse)
async def blog_home():
    return FileResponse(BASE_DIR / "blog.html")


@app.get("/chat-ui", response_class=FileResponse)
async def chat_ui():
    return FileResponse(BASE_DIR / "index.html")


@app.post("/chat", response_model=ChatResponse)  # 定义 POST 方法的 /chat 接口
async def chat(request: ChatRequest):
    try:
        result = rag_chat_instance.chat(request.question)  # 调用 RAG 实例的 chat 方法
        return ChatResponse(**result)  # 返回
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/rebuild-vector-store")  # 定义 POST 方法的 /rebuild-vector-store 接口
async def rebuild_vector_store():
    try:
        # 调用创建向量数据库
        new_vector_store = vector_store.create_vector_store()

        # 将最新的向量库对象重新挂载到 RAG 实例上
        rag_chat_instance.vector_store = new_vector_store
        rag_chat_instance.clear_history()  # 清空聊天历史
        return {"message": "Vector store rebuilt successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/clear-history")  # 定义 POST 方法的 /clear-history 接口
async def clear_history():
    try:
        rag_chat_instance.clear_history()  # 调用 RAG 实例的清空历史方法
        return {"message": "Chat history cleared successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")  # 定义 GET 方法的 /health 接口
async def health():
    return {"status": "healthy"}  # 返回健康状态
