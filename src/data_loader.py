import os
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def load_documents(directory: str = "data/") -> List[Document]:
    """
    지정된 디렉토리(기본값: data/) 내의 모든 Markdown(.md) 파일을 로드합니다.
    재귀적으로 하위 폴더까지 탐색합니다.

    Args:
        directory (str): 로드할 파일들이 위치한 디렉토리 경로

    Returns:
        List[Document]: 로드된 LangChain Document 객체 리스트

    Raises:
        FileNotFoundError: 지정된 디렉토리가 존재하지 않을 경우 발생
    """
    if not os.path.exists(directory):
        print(f"Warning: Directory {directory} not found. Creating it...")
        os.makedirs(directory, exist_ok=True)
        return []

    print(f"Loading documents from {directory}...")
    
    # langchain_community의 로더들은 Windows에서 'pwd' 모듈 관련 이슈가 발생할 수 있어
    # 표준 파이썬 open() 함수를 사용하여 직접 로드합니다.
    import glob

    docs = []
    md_files = glob.glob(os.path.join(directory, "**/*.md"), recursive=True)
    
    for filepath in md_files:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            # LangChain Document 객체로 변환하여 리스트에 추가
            docs.append(Document(page_content=content, metadata={"source": filepath}))
        except Exception as e:
            print(f"Warning: Failed to load {filepath}. Error: {e}")
    
    print(f"Successfully loaded {len(docs)} documents.")
    return docs

def chunk_documents(
    docs: List[Document],
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> List[Document]:
    """
    로드된 고정 크기의 텍스트 조각(Chunk)으로 분할합니다.
    검색 효율을 높이기 위해 RecursiveCharacterTextSplitter를 사용합니다.

    Args:
        docs (List[Document]): 분할할 원본 Document 리스트
        chunk_size (int): 각 청크의 최대 문자 수
        chunk_overlap (int): 청크 간의 중첩 문자 수 (문맥 유지를 위함)

    Returns:
        List[Document]: 분할된 청크 Document 리스트
    """
    print(f"Splitting {len(docs)} documents into chunks (size={chunk_size}, overlap={chunk_overlap})...")
    
    # RecursiveCharacterTextSplitter는 단락, 문장, 단어 단위로 문맥을 해치지 않게 분할합니다.
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        add_start_index=True, # 청크가 원본 문서의 어디서 시작하는지 인덱스 저장
    )
    
    chunks = text_splitter.split_documents(docs)
    print(f"Created {len(chunks)} chunks from {len(docs)} documents.")
    return chunks

if __name__ == "__main__":
    # 간단한 작동 확인용 코드
    try:
        documents = load_documents("data/")
        if documents:
            chunks = chunk_documents(documents)
            if chunks:
                print(f"Sample chunk: {chunks[0].page_content[:100]}...")
        else:
            print("No documents found to process.")
    except Exception as e:
        print(f"Error during execution: {e}")
