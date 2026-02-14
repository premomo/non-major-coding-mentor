"""
LangGraph 기반 대화 흐름 제어 봇
TRD 5.2절의 상태 전환 로직을 구현합니다.
"""

from typing import TypedDict, List, Annotated
from langchain_core.documents import Document
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from src.config import Config
from src.vectorstore import get_vectorstore
from src.prompts import EASY_MODE_SYSTEM_PROMPT, DETAILED_MODE_SYSTEM_PROMPT
import operator

# 상태 정의 (TRD 2.2절)
class ChatState(TypedDict):
    """대화 상태를 관리하는 TypedDict"""
    question: str                           # 사용자 질문
    context: List[Document]                 # 검색된 문서들
    answer: str                             # 최종 답변
    sources: List[dict]                     # 소스 문서 정보
    chat_history: Annotated[List[BaseMessage], operator.add]  # 대화 히스토리
    easy_mode: bool                         # 쉬운 모드 ON/OFF

def retrieval_node(state: ChatState) -> ChatState:
    """
    벡터 저장소에서 관련 문서를 검색하는 노드
    
    Args:
        state: 현재 상태 (question 포함)
        
    Returns:
        ChatState: 업데이트된 상태 (context 추가)
    """
    print(f"🔍 검색 중: '{state['question']}'")
    
    # 벡터 저장소 로드
    vectorstore = get_vectorstore()
    
    # 유사도 검색 (상위 3개)
    docs = vectorstore.similarity_search(state["question"], k=3)
    
    print(f"✅ {len(docs)}개 문서 검색 완료")
    
    # 소스 정보 추출
    sources = [
        {
            "source": doc.metadata.get("source", "Unknown"),
            "content": doc.page_content[:100] + "..."
        }
        for doc in docs
    ]
    
    return {
        **state,
        "context": docs,
        "sources": sources
    }

def generation_node(state: ChatState) -> ChatState:
    """
    검색된 문서를 바탕으로 답변을 생성하는 노드
    
    Args:
        state: 현재 상태 (question, context, chat_history 포함)
        
    Returns:
        ChatState: 업데이트된 상태 (answer 추가)
    """
    print("💭 답변 생성 중...")
    
    # 컨텍스트 구성
    context_text = "\n\n".join([doc.page_content for doc in state["context"]])
    
    # 프롬프트 선택
    if state.get("easy_mode", True):
        system_prompt = EASY_MODE_SYSTEM_PROMPT
    else:
        system_prompt = DETAILED_MODE_SYSTEM_PROMPT
    
    # 프롬프트에 컨텍스트와 질문 삽입
    prompt = system_prompt.format(
        context=context_text,
        question=state["question"]
    )
    
    # LLM 호출
    llm = ChatOpenAI(
        model=Config.CHAT_MODEL,
        temperature=0.7,
        openai_api_key=Config.OPENAI_API_KEY
    )
    
    # 대화 히스토리 포함하여 메시지 구성
    # 이전 대화를 참조할 수 있도록 히스토리를 먼저 추가
    messages = state.get("chat_history", []).copy()
    messages.append(HumanMessage(content=prompt))
    
    response = llm.invoke(messages)
    answer = response.content
    
    print("✅ 답변 생성 완료")
    
    # 대화 히스토리 업데이트 (현재 질문과 답변 추가)
    new_history = [
        HumanMessage(content=state["question"]),
        AIMessage(content=answer)
    ]
    
    return {
        **state,
        "answer": answer,
        "chat_history": new_history
    }

def create_graph():
    """
    LangGraph StateGraph를 생성하고 컴파일합니다.
    
    Returns:
        컴파일된 그래프
    """
    # 상태 그래프 정의
    workflow = StateGraph(ChatState)
    
    # 노드 추가
    workflow.add_node("retrieval", retrieval_node)
    workflow.add_node("generation", generation_node)
    
    # 엣지 추가 (실행 순서)
    workflow.add_edge("retrieval", "generation")
    workflow.add_edge("generation", END)
    
    # 진입점 설정
    workflow.set_entry_point("retrieval")
    
    # 그래프 컴파일
    return workflow.compile()

if __name__ == "__main__":
    """간단한 테스트"""
    try:
        Config.validate()
        
        # 그래프 생성
        graph = create_graph()
        
        # 테스트 질문
        test_question = "스택 설명해줘"
        print(f"\n{'='*50}")
        print(f"질문: {test_question}")
        print(f"{'='*50}\n")
        
        # 실행
        result = graph.invoke({
            "question": test_question,
            "chat_history": [],
            "easy_mode": True,
            "context": [],
            "answer": "",
            "sources": []
        })
        
        # 결과 출력
        print(f"\n{'='*50}")
        print("📝 답변:")
        print(f"{'='*50}")
        print(result["answer"])
        
        print(f"\n{'='*50}")
        print("📚 참고 문서:")
        print(f"{'='*50}")
        for i, source in enumerate(result["sources"], 1):
            print(f"{i}. {source['source']}")
            print(f"   {source['content']}\n")
        
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        import traceback
        traceback.print_exc()
