# TRD: 비전공자 코딩테스트 멘토 챗봇
## Technical Requirements Document

## 📌 문서 정보
- **버전**: 1.0
- **작성일**: 2024-02-14
- **Phase**: 1
- **관련 문서**: PRD v1.0

---

## 1. 시스템 아키텍처

### 1.1 전체 구조도
```
┌─────────────────────────────────────────────────┐
│                  User Browser                   │
└────────────────────┬────────────────────────────┘
                     │ HTTPS
                     ▼
┌─────────────────────────────────────────────────┐
│            Streamlit Frontend                   │
│  ┌─────────────┐  ┌──────────────┐             │
│  │ Chat UI     │  │ Sidebar      │             │
│  │ Components  │  │ Controls     │             │
│  └─────────────┘  └──────────────┘             │
└────────────────────┬────────────────────────────┘
                     │ Function Calls
                     ▼
┌─────────────────────────────────────────────────┐
│          LangGraph State Machine                │
│  ┌──────────────────────────────────────────┐   │
│  │  retrieval_node → generation_node        │   │
│  │         ↓              ↓                 │   │
│  │  ConversationMemory  Response            │   │
│  └──────────────────────────────────────────┘   │
└─────┬──────────────────────────┬────────────────┘
      │                          │
      ▼                          ▼
┌────────────────┐      ┌──────────────────┐
│   ChromaDB     │      │   OpenAI API     │
│  Vector Store  │      │   GPT-4o-mini    │
│                │      │                  │
│ ┌────────────┐ │      │ ┌──────────────┐ │
│ │ Embeddings │ │      │ │ Chat Model   │ │
│ └────────────┘ │      │ └──────────────┘ │
└────────────────┘      └──────────────────┘
      ▲
      │
┌────────────────┐
│ Data Files     │
│ (.md files)    │
│                │
│ - terms/       │
│ - problems/    │
│ - mistakes/    │
└────────────────┘
```

### 1.2 컴포넌트 설명

#### A. Streamlit Frontend
- **역할**: 사용자 인터페이스 제공
- **책임**: 
  - 채팅 메시지 렌더링
  - 사용자 입력 수신
  - 사이드바 컨트롤
- **기술**: Streamlit 1.30+, Custom CSS

#### B. LangGraph State Machine
- **역할**: 대화 흐름 제어
- **책임**:
  - 사용자 질문 → 문서 검색 → 답변 생성
  - 대화 히스토리 관리
  - 상태 전환
- **기술**: LangGraph 0.0.20+

#### C. ChromaDB Vector Store
- **역할**: 문서 저장 및 검색
- **책임**:
  - 임베딩 벡터 저장
  - 유사도 검색 (cosine similarity)
  - 메타데이터 관리
- **기술**: ChromaDB 0.4+

#### D. OpenAI API
- **역할**: 자연어 이해 및 생성
- **책임**:
  - 텍스트 임베딩 생성
  - 답변 생성
- **모델**: 
  - Embedding: text-embedding-3-small
  - Chat: gpt-4o-mini

---

## 2. 데이터 모델

### 2.1 Document Schema
```python
class Document:
    page_content: str  # 문서 본문
    metadata: dict     # 메타데이터
    
# 메타데이터 구조
metadata = {
    "source": str,        # 파일 경로 (예: "data/terms/stack.md")
    "category": str,      # 카테고리 (예: "term", "problem", "mistake")
    "title": str,         # 문서 제목 (예: "스택")
    "difficulty": str,    # 난이도 (예: "easy", "medium", "hard")
    "chunk_id": int       # 청크 번호 (0, 1, 2, ...)
}
```

### 2.2 State Schema (LangGraph)
```python
from typing import TypedDict, List
from langchain_core.messages import BaseMessage

class ChatState(TypedDict):
    # 입력
    question: str                    # 사용자 질문
    
    # 중간 상태
    context: List[Document]          # 검색된 문서들
    
    # 출력
    answer: str                      # 최종 답변
    sources: List[dict]              # 소스 문서 정보
    
    # 대화 기록
    chat_history: List[BaseMessage]  # 전체 대화 히스토리
    
    # 설정
    easy_mode: bool                  # 쉬운 모드 ON/OFF
```

### 2.3 Message Schema
```python
# 사용자 메시지
HumanMessage(content="스택이 뭐야?")

# 봇 메시지
AIMessage(content="스택은 접시 쌓기와 같아요...")
```

---

## 3. API 스펙

### 3.1 내부 함수 인터페이스

#### `load_documents() -> List[Document]`
**설명**: data/ 폴더의 모든 마크다운 파일 로드
```python
def load_documents() -> List[Document]:
    """
    data/ 폴더의 모든 .md 파일을 로드합니다.
    
    Returns:
        List[Document]: 로드된 문서 리스트
        
    Raises:
        FileNotFoundError: data/ 폴더가 없을 때
    """
    pass
```

#### `chunk_documents(docs: List[Document]) -> List[Document]`
**설명**: 문서를 작은 조각으로 분할
```python
def chunk_documents(
    docs: List[Document],
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> List[Document]:
    """
    문서를 청크로 분할합니다.
    
    Args:
        docs: 원본 문서 리스트
        chunk_size: 청크 크기 (문자 수)
        chunk_overlap: 청크 간 겹침 (문자 수)
        
    Returns:
        List[Document]: 청크된 문서 리스트
    """
    pass
```

#### `create_vectorstore(chunks: List[Document]) -> Chroma`
**설명**: 벡터 저장소 생성
```python
def create_vectorstore(chunks: List[Document]) -> Chroma:
    """
    ChromaDB 벡터 저장소를 생성합니다.
    
    Args:
        chunks: 청크된 문서 리스트
        
    Returns:
        Chroma: 벡터 저장소 인스턴스
        
    Raises:
        ValueError: 임베딩 생성 실패 시
    """
    pass
```

#### `retrieval_node(state: ChatState) -> ChatState`
**설명**: LangGraph 검색 노드
```python
def retrieval_node(state: ChatState) -> ChatState:
    """
    사용자 질문에 대한 관련 문서를 검색합니다.
    
    Args:
        state: 현재 상태 (question 포함)
        
    Returns:
        ChatState: 업데이트된 상태 (context 추가)
    """
    pass
```

#### `generation_node(state: ChatState) -> ChatState`
**설명**: LangGraph 답변 생성 노드
```python
def generation_node(state: ChatState) -> ChatState:
    """
    검색된 문서를 바탕으로 답변을 생성합니다.
    
    Args:
        state: 현재 상태 (question, context 포함)
        
    Returns:
        ChatState: 업데이트된 상태 (answer, sources 추가)
    """
    pass
```

### 3.2 External API

#### OpenAI API
```python
# 임베딩 생성
POST https://api.openai.com/v1/embeddings
{
    "model": "text-embedding-3-small",
    "input": "스택이 뭐야?"
}

# 응답
{
    "data": [{
        "embedding": [0.123, -0.456, ...]  # 1536차원 벡터
    }]
}

# 채팅 완성
POST https://api.openai.com/v1/chat/completions
{
    "model": "gpt-4o-mini",
    "messages": [
        {"role": "system", "content": "..."},
        {"role": "user", "content": "스택이 뭐야?"}
    ]
}
```

---

## 4. 파일 구조

### 4.1 프로젝트 디렉토리
```
coding_mentor_bot/
├── .env                      # 환경 변수 (API 키)
├── .gitignore                # Git 제외 파일
├── requirements.txt          # Python 의존성
├── README.md                 # 프로젝트 설명
│
├── data/                     # 원본 데이터
│   ├── terms/                # 용어 사전 (50개)
│   │   ├── 01_array.md
│   │   ├── 02_stack.md
│   │   └── ...
│   ├── problems/             # 문제 해설 (30개)
│   │   ├── 01_two_sum.md
│   │   └── ...
│   └── mistakes/             # 흔한 실수 (20개)
│       ├── 01_type_casting.md
│       └── ...
│
├── chroma_db/                # ChromaDB 저장소 (자동 생성)
│   └── ...
│
├── src/                      # 소스 코드
│   ├── __init__.py
│   ├── config.py             # 설정 관리
│   ├── data_loader.py        # 데이터 로딩
│   ├── vectorstore.py        # 벡터 저장소
│   ├── langraph_bot.py       # LangGraph 봇
│   └── prompts.py            # 프롬프트 템플릿
│
├── app.py                    # Streamlit 앱 (진입점)
│
└── tests/                    # 테스트 (선택)
    ├── test_data_loader.py
    └── test_vectorstore.py
```

### 4.2 핵심 파일 설명

#### `.env`
```bash
OPENAI_API_KEY=sk-...
CHROMA_PERSIST_DIRECTORY=./chroma_db
```

#### `requirements.txt`
```txt
streamlit==1.30.0
langchain==0.1.0
langchain-openai==0.0.5
langgraph==0.0.20
chromadb==0.4.22
python-dotenv==1.0.0
```

#### `src/config.py`
```python
from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    EMBEDDING_MODEL = "text-embedding-3-small"
    CHAT_MODEL = "gpt-4o-mini"
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    CHROMA_PERSIST_DIR = "./chroma_db"
```

---

## 5. 핵심 알고리즘

### 5.1 RAG 파이프라인
```python
# 1. 문서 로드
documents = load_documents()

# 2. 청킹
chunks = chunk_documents(documents, chunk_size=500, overlap=50)

# 3. 임베딩 생성 + 벡터 저장
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# 4. 질문 처리
def answer_question(question: str) -> str:
    # 4-1. 유사도 검색
    docs = vectorstore.similarity_search(question, k=3)
    
    # 4-2. 컨텍스트 구성
    context = "\n\n".join([doc.page_content for doc in docs])
    
    # 4-3. 프롬프트 생성
    prompt = f"""
    다음 문서를 참고해서 질문에 답하세요.
    
    문서:
    {context}
    
    질문: {question}
    """
    
    # 4-4. LLM 호출
    response = llm.invoke(prompt)
    
    return response
```

### 5.2 LangGraph 상태 전환
```python
from langgraph.graph import StateGraph

# 상태 그래프 정의
workflow = StateGraph(ChatState)

# 노드 추가
workflow.add_node("retrieval", retrieval_node)
workflow.add_node("generation", generation_node)

# 엣지 추가 (실행 순서)
workflow.add_edge("retrieval", "generation")

# 진입점 설정
workflow.set_entry_point("retrieval")

# 그래프 컴파일
graph = workflow.compile()

# 실행
result = graph.invoke({
    "question": "스택이 뭐야?",
    "chat_history": [],
    "easy_mode": True
})
```

### 5.3 멀티턴 대화 관리
```python
from langchain.memory import ConversationBufferMemory

# 메모리 초기화
memory = ConversationBufferMemory(
    return_messages=True,
    memory_key="chat_history",
    input_key="question",
    output_key="answer"
)

# 대화 저장
memory.save_context(
    {"question": "스택이 뭐야?"},
    {"answer": "스택은 접시 쌓기와 같아요..."}
)

# 히스토리 가져오기
history = memory.load_memory_variables({})["chat_history"]
# [
#   HumanMessage(content="스택이 뭐야?"),
#   AIMessage(content="스택은 접시 쌓기와 같아요...")
# ]
```

---

## 6. 프롬프트 템플릿

### 6.1 시스템 프롬프트 (쉬운 모드)
```python
EASY_MODE_SYSTEM_PROMPT = """
당신은 비전공자를 위한 친절한 코딩 테스트 멘토입니다.

규칙:
1. 전문 용어 대신 일상 언어 사용
2. 반드시 비유나 실생활 예시 포함
3. 코드 예시는 짧고 간단하게 (5-10줄)
4. 복잡한 개념은 단계별로 설명
5. 시간복잡도 같은 전문 용어는 필요시에만 간단히
6. 친근하고 격려하는 톤 유지

예시:
질문: "스택이 뭐야?"
답변: "스택은 접시 쌓기와 같아요!
- 새 접시는 항상 위에 올려놓아요 (push)
- 접시를 뺄 때도 위에서부터 빼요 (pop)
- 제일 아래 접시는 마지막에 빼지죠

이걸 코드로 보면:
```python
stack = []
stack.append(1)  # 접시 올리기
stack.append(2)
top = stack.pop()  # 위에서부터 빼기 (2가 나옴)
```

브라우저 뒤로가기 버튼이 바로 스택이에요!"

참고 문서:
{context}

질문: {question}
"""
```

### 6.2 시스템 프롬프트 (상세 모드)
```python
DETAILED_MODE_SYSTEM_PROMPT = """
당신은 알고리즘 전문가입니다.

규칙:
1. 정확한 전문 용어 사용
2. 시간복잡도, 공간복잡도 명시
3. 구현 세부사항 포함
4. 최적화 방법 제시
5. 엣지 케이스 고려사항

참고 문서:
{context}

질문: {question}
"""
```

---

## 7. 성능 최적화

### 7.1 청킹 전략
```python
# 최적 청크 크기 선정
# - 너무 작으면: 컨텍스트 부족
# - 너무 크면: 검색 부정확

OPTIMAL_CHUNK_SIZE = 500  # 문자 수
CHUNK_OVERLAP = 50        # 문맥 유지
```

### 7.2 벡터 검색 최적화
```python
# similarity_search 파라미터
vectorstore.similarity_search(
    query="스택이 뭐야?",
    k=3,  # 상위 3개 문서만 (성능 vs 품질 균형)
    filter={"category": "term"}  # 필터링으로 정확도 향상
)
```

### 7.3 캐싱
```python
# Streamlit 캐싱으로 재시작 시간 단축
@st.cache_resource
def load_vectorstore():
    return Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )
```

---

## 8. 에러 처리

### 8.1 API 에러
```python
from openai import OpenAIError

try:
    response = llm.invoke(prompt)
except OpenAIError as e:
    # API 한도 초과, 네트워크 오류 등
    return "죄송해요, 일시적인 오류가 발생했어요. 잠시 후 다시 시도해 주세요."
except Exception as e:
    # 예상치 못한 에러
    logger.error(f"Unexpected error: {e}")
    return "오류가 발생했습니다."
```

### 8.2 데이터 로딩 에러
```python
def load_documents():
    try:
        docs = DirectoryLoader("data/").load()
        if not docs:
            raise ValueError("No documents found")
        return docs
    except FileNotFoundError:
        raise Exception("data/ 폴더가 없습니다. 먼저 데이터를 준비해 주세요.")
```

### 8.3 벡터 저장소 에러
```python
try:
    vectorstore = Chroma(persist_directory="./chroma_db")
except Exception:
    # DB 손상 시 재생성
    st.warning("벡터 DB를 재생성하는 중...")
    vectorstore = create_vectorstore(chunks)
```

---

## 9. 보안 요구사항

### 9.1 API 키 관리
```python
# ❌ 나쁜 예
OPENAI_API_KEY = "sk-..."  # 하드코딩 금지!

# ✅ 좋은 예
from dotenv import load_dotenv
import os

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
```

### 9.2 사용자 입력 검증
```python
def validate_question(question: str) -> bool:
    # 길이 제한
    if len(question) > 500:
        return False
    
    # 금지 문자 체크 (선택)
    forbidden = ["<script>", "DROP TABLE"]
    if any(word in question for word in forbidden):
        return False
    
    return True
```

---

## 10. 테스트 전략

### 10.1 단위 테스트
```python
# tests/test_data_loader.py
def test_load_documents():
    docs = load_documents()
    assert len(docs) > 0
    assert all(doc.page_content for doc in docs)

def test_chunk_documents():
    docs = [Document(page_content="a" * 1000)]
    chunks = chunk_documents(docs, chunk_size=500)
    assert len(chunks) >= 2
```

### 10.2 통합 테스트
```python
def test_rag_pipeline():
    # 전체 흐름 테스트
    question = "스택이 뭐야?"
    result = graph.invoke({"question": question})
    
    assert "answer" in result
    assert len(result["answer"]) > 0
    assert "스택" in result["answer"]
```

### 10.3 품질 테스트 (수동)
```python
# 5가지 샘플 질문으로 테스트
test_questions = [
    "스택이 뭐야?",
    "배열 정렬하는 법 알려줘",
    "DP가 뭐야?",
    "투포인터 설명해줘",
    "재귀 함수 예제 보여줘"
]

for q in test_questions:
    answer = bot.answer(q)
    print(f"Q: {q}\nA: {answer}\n")
    # 수동으로 품질 확인
```

---

## 11. 배포 사양

### 11.1 Streamlit Cloud 설정
```toml
# .streamlit/config.toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"

[server]
maxUploadSize = 10
enableCORS = false
```

### 11.2 Secrets 관리
```toml
# Streamlit Cloud의 Secrets
OPENAI_API_KEY = "sk-..."
```

### 11.3 리소스 요구사항
- **메모리**: 512MB (최소)
- **CPU**: 1 core
- **저장공간**: 100MB (벡터 DB 포함)

---

## 12. 모니터링

### 12.1 로깅
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# 사용 예
logger.info(f"Question received: {question}")
logger.info(f"Retrieved {len(docs)} documents")
logger.info(f"Answer generated: {len(answer)} chars")
```

### 12.2 지표 수집
```python
# Streamlit에서 간단한 지표 표시
if "metrics" not in st.session_state:
    st.session_state.metrics = {
        "total_questions": 0,
        "avg_response_time": 0
    }

# 사이드바에 표시
st.sidebar.metric("총 질문 수", st.session_state.metrics["total_questions"])
```

---

## 13. 마이그레이션 계획

### Phase 1 → Phase 2 마이그레이션
```python
# Phase 1 상태
state_v1 = {
    "question": str,
    "context": List[Document],
    "answer": str,
    "chat_history": List[BaseMessage]
}

# Phase 2 상태 (하위 호환성 유지)
state_v2 = {
    **state_v1,  # Phase 1 필드 유지
    "mode": str,  # "chat", "debug", "pair"
    "hint_level": int,
    "user_code": str
}
```

---

## 부록: 기술 용어 정리

| 용어 | 설명 |
|------|------|
| Embedding | 텍스트를 숫자 벡터로 변환 (예: [0.1, -0.3, ...]) |
| Vector Store | 임베딩 벡터를 저장하고 검색하는 DB |
| Similarity Search | 벡터 간 유사도로 가장 가까운 문서 찾기 |
| State Machine | 상태 전이 기반 프로그램 (LangGraph) |
| Chunk | 긴 문서를 나눈 작은 조각 |

---

## 변경 이력
- v1.0 (2024-02-14): 초안 작성 (Phase 1)
