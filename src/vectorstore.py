import os
from typing import List
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from src.config import Config

def create_vectorstore(chunks: List[Document]) -> Chroma:
    """
    텍스트 청크를 받아 임베딩을 생성하고 ChromaDB에 저장합니다.

    Args:
        chunks (List[Document]): 분할된 Document 리스트

    Returns:
        Chroma: 생성된 벡터 저장소 인스턴스
    """
    print("Initializing OpenAI Embeddings...")
    embeddings = OpenAIEmbeddings(
        model=Config.EMBEDDING_MODEL,
        openai_api_key=Config.OPENAI_API_KEY
    )

    print(f"Creating vector store at {Config.CHROMA_PERSIST_DIR}...")
    # ChromaDB를 사용하여 벡터 저장소를 생성하고 디스크에 저장(Persist)합니다.
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=Config.CHROMA_PERSIST_DIR
    )
    
    # Chroma 0.4+ 에서는 persist() 호출이 필수는 아니지만, 명시적으로 완료를 알림
    print("Vector store created and persisted successfully.")
    return vectorstore

def get_vectorstore() -> Chroma:
    """
    기존에 저장된 벡터 저장소를 로드합니다.
    
    Returns:
        Chroma: 로드된 벡터 저장소 인스턴스
    """
    embeddings = OpenAIEmbeddings(
        model=Config.EMBEDDING_MODEL,
        openai_api_key=Config.OPENAI_API_KEY
    )
    
    return Chroma(
        persist_directory=Config.CHROMA_PERSIST_DIR,
        embedding_function=embeddings
    )

if __name__ == "__main__":
    # 간단한 검색 테스트를 위한 메인 블록
    from src.data_loader import load_documents, chunk_documents
    
    try:
        Config.validate()
        
        # 1. 문서 로드 및 분할 (테스트용 데이터가 있다고 가정)
        # 만약 실제 데이터가 없다면 테스트가 실패할 것이므로 샘플 데이터를 먼저 확인
        test_data_path = "data/"
        if not any(fname.endswith('.md') for root, dirs, files in os.walk(test_data_path) for fname in files):
            print("No .md files found in data/. Please create a sample file first.")
        else:
            docs = load_documents(test_data_path)
            chunks = chunk_documents(docs)
            
            # 2. 벡터 저장소 생성
            vs = create_vectorstore(chunks)
            
            # 3. 검색 테스트
            query = "스택이 뭐야?"
            print(f"\n🔍 검색어: '{query}'")
            results = vs.similarity_search(query, k=3)
            
            print(f"\n검색 결과 ({len(results)}개):")
            for i, doc in enumerate(results, 1):
                print(f"--- 결과 {i} ---")
                print(f"출처: {doc.metadata.get('source')}")
                print(f"내용: {doc.page_content[:200]}...")
                
    except Exception as e:
        print(f"Error during vector store test: {e}")
