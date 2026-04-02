import os  # 导入操作系统模块，用于获取环境变量
from langchain_openai import ChatOpenAI  # 从 langchain_openai 导入 ChatOpenAI 类
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder  # 导入聊天提示模板和消息占位符
from langchain_core.output_parsers import StrOutputParser  # 从 langchain_core 导入字符串输出解析器
from langchain_core.messages import HumanMessage, AIMessage  # 从 langchain_core 导入人类消息和 AI 消息类
from vector_store import get_vector_store  # 从 vector_store 模块导入获取向量存储的函数
from dotenv import load_dotenv  # 从 dotenv 导入环境变量加载器

load_dotenv()  # 加载 .env 文件中的环境变量


class RAGChat:  # 定义 RAG 聊天类
    def __init__(self):  # 初始化方法
        self.vector_store = get_vector_store()  # 获取向量存储实例
        self.llm = self._init_llm()  # 初始化大语言模型
        self.chain = self._create_chain()  # 创建处理链
        self.chat_history = []  # 初始化聊天历史记录列表

    def _init_llm(self):  # 定义初始化大语言模型的私有方法
        return ChatOpenAI(
            model=os.getenv("QWEN_MODEL", "qwen3-turbo"),  # 设置模型名称
            api_key=os.getenv("QWEN_API_KEY"),  # 设置 API 密钥
            base_url=os.getenv("QWEN_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1"),  # 设置 API 基础 URL
            temperature=0.7  # 设置温度参数，控制输出的随机性
        )

    def _create_chain(self):  # 定义创建处理链的私有方法
        prompt = ChatPromptTemplate.from_messages([  # 从消息列表创建聊天提示模板
            ("system", "你是一个专业的餐饮智能的AI助手。请根据以下上下文信息回答用户的问题。如果上下文中没有相关信息，请坦诚告知用户，不要编造信息。\n\n上下文：\n{context}"),  # 系统提示消息
            MessagesPlaceholder(variable_name="chat_history"),  # 聊天历史占位符
            ("human", "{question}")  # 人类消息占位符
        ])

        # 简化链式调用：直接将 prompt 接入 llm 和解析器
        chain = prompt | self.llm | StrOutputParser()
        return chain  # 返回处理链

    def chat(self, question: str):  # 定义聊天方法
        # 正确设置 k 值的传参方式
        retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        context_docs = retriever.invoke(question)  # 根据用户问题检索相关文档

        # 手动将多个文档内容用换行符连接为一整段上下文文本
        context_str = "\n\n".join(doc.page_content for doc in context_docs)

        # 触发链式调用
        response = self.chain.invoke({
            "context": context_str,  # 传入已经格式化好的字符串
            "chat_history": self.chat_history,  # 传入聊天历史
            "question": question  # 传入用户问题
        })

        # 记录对话历史
        self.chat_history.append(HumanMessage(content=question))
        self.chat_history.append(AIMessage(content=response))

        if len(self.chat_history) > 10:  # 如果聊天历史超过 10 条消息
            self.chat_history = self.chat_history[-10:]  # 只保留最近 10 条消息

        return {  # 返回包含答案和来源的字典
            "answer": response,  # AI 的回答
            "sources": [doc.page_content for doc in context_docs]  # 相关文档内容列表
        }

    def clear_history(self):  # 定义清空聊天历史的方法
        self.chat_history = []  # 将聊天历史重置为空列表


rag_chat_instance = RAGChat()  # 创建 RAGChat 类的全局实例