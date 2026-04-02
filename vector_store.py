import os  # 导入操作系统模块，用于文件和目录操作
from typing import List  # 从 typing 模块导入 List 类型，用于类型注解
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader  # 导入目录和 PDF 加载器
from langchain_text_splitters import RecursiveCharacterTextSplitter  # 导入文本分割器
# 修复警告：从正确的最新包中导入 HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma  # 从 langchain_chroma 导入 Chroma 向量数据库
from dotenv import load_dotenv  # 从 dotenv 导入环境变量加载器

load_dotenv()  # 加载 .env 文件中的环境变量

CHROMA_PERSIST_DIR = "./chroma_db"  # 定义 Chroma 数据库持久化存储目录
DOCUMENTS_DIR = "./doc"  # 定义文档存储目录

# 性能优化：定义一个全局变量，用于缓存向量数据库实例，避免每次请求都读写磁盘
_GLOBAL_VECTOR_STORE = None


def load_documents() -> List:  # 定义加载文档的函数，返回文档列表
    loader = DirectoryLoader(
        DOCUMENTS_DIR,  # 指定文档目录
        glob="**/*.pdf",  # 匹配所有 .pdf 文件
        loader_cls=PyPDFLoader,  # 使用 PDF 加载器类
    )
    return loader.load()  # 加载文档并返回


def split_documents(documents: List) -> List:  # 定义分割文档的函数
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,  # 每个文本块的大小为 500 字符
        chunk_overlap=100,  # 文本块之间的重叠部分为 100 字符
        length_function=len  # 使用 len 函数计算文本长度
    )
    return text_splitter.split_documents(documents)  # 分割文档并返回


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="./bge-small-zh",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def create_vector_store():  # 定义创建向量存储的函数
    global _GLOBAL_VECTOR_STORE
    documents = load_documents()  # 加载文档
    if not documents:  # 如果没有找到文档
        print("未找到相关文档")  # 打印提示信息
        return None  # 返回 None

    splits = split_documents(documents)  # 分割文档
    embeddings = get_embeddings()  # 获取嵌入模型

    vector_store = Chroma.from_documents(  # 从文档创建 Chroma 向量存储
        documents=splits,
        embedding=embeddings,
        persist_directory=CHROMA_PERSIST_DIR
    )

    _GLOBAL_VECTOR_STORE = vector_store  # 更新全局缓存
    return vector_store  # 返回向量存储实例


def get_vector_store():  # 定义获取向量存储的函数
    global _GLOBAL_VECTOR_STORE

    # 如果内存中已经有加载好的向量库，直接返回，不再读写磁盘
    if _GLOBAL_VECTOR_STORE is not None:
        return _GLOBAL_VECTOR_STORE

    embeddings = get_embeddings()  # 获取嵌入模型

    if os.path.exists(CHROMA_PERSIST_DIR):  # 如果持久化目录存在
        _GLOBAL_VECTOR_STORE = Chroma(  # 加载已有的 Chroma 并缓存
            persist_directory=CHROMA_PERSIST_DIR,
            embedding_function=embeddings
        )
        return _GLOBAL_VECTOR_STORE

    return create_vector_store()  # 否则创建新的向量存储


def similarity_search(query: str, k: int = 3):  # 定义相似度搜索函数
    vector_store = get_vector_store()  # 获取向量存储（现在直接走内存了，非常快）
    if not vector_store:  # 如果向量存储不存在
        return []  # 返回空列表

    return vector_store.similarity_search(query, k=k)  # 执行相似度搜索并返回结果
