"""
Streamlit 기반 코딩 멘토 챗봇 UI
IA.md 7.1절 레이아웃과 Userflow 3.1절 기본 질문 응답 플로우를 구현합니다.
"""

import streamlit as st
from src.langraph_bot import create_graph
from src.config import Config

# 페이지 설정
st.set_page_config(
    page_title="비전공자 코딩테스트 멘토",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 세션 상태 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []
if "graph" not in st.session_state:
    try:
        Config.validate()
        st.session_state.graph = create_graph()
    except Exception as e:
        st.error(f"초기화 오류: {e}")
        st.stop()

# 사이드바 (IA.md 2.2절)
with st.sidebar:
    st.title("⚙️ 설정")
    
    # 쉬운 모드 토글
    easy_mode = st.toggle(
        "🎯 쉬운 모드",
        value=True,
        help="비전공자를 위한 쉬운 설명 모드"
    )
    
    st.divider()
    
    # 정보 표시
    st.markdown("### 📖 사용 방법")
    st.markdown("""
    1. 아래 샘플 질문을 클릭하거나
    2. 직접 질문을 입력하세요
    3. 쉬운 모드에서는 비유와 예시로 설명합니다
    """)
    
    st.divider()
    
    # 대화 초기화 버튼
    if st.button("🗑️ 대화 초기화", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# 메인 영역
st.title("🤖 비전공자 코딩테스트 멘토")
st.markdown("코딩 테스트 개념을 쉽게 설명해드립니다!")

# 샘플 질문 버튼 (IA.md 2.3절, 3개 고정)
st.markdown("### 💡 샘플 질문")
col1, col2, col3 = st.columns(3)

sample_questions = [
    "스택과 큐 차이점이 뭐야?",
    "배열 정렬은 어떻게 해?",
    "재귀 함수 설명해줘"
]

with col1:
    if st.button(sample_questions[0], use_container_width=True):
        st.session_state.current_question = sample_questions[0]

with col2:
    if st.button(sample_questions[1], use_container_width=True):
        st.session_state.current_question = sample_questions[1]

with col3:
    if st.button(sample_questions[2], use_container_width=True):
        st.session_state.current_question = sample_questions[2]

st.divider()

# 대화 히스토리 표시 (IA.md 3.1절)
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
            # 봇 메시지의 경우 소스 정보 표시
            if message["role"] == "assistant" and "sources" in message:
                with st.expander("📚 참고 문서"):
                    for i, source in enumerate(message["sources"], 1):
                        st.caption(f"{i}. {source['source']}")
                        st.text(source['content'])

# 질문 입력 처리
user_input = None

# 샘플 질문 버튼 클릭 처리
if "current_question" in st.session_state:
    user_input = st.session_state.current_question
    del st.session_state.current_question

# 채팅 입력창 (IA.md 2.3절)
if prompt := st.chat_input("💬 질문을 입력하세요..."):
    user_input = prompt

# 질문 처리 (Userflow 3.1절 기본 질문 응답 플로우)
if user_input:
    # 사용자 메시지 추가
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    # 사용자 메시지 표시
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # 봇 응답 생성
    with st.chat_message("assistant"):
        with st.spinner("💭 생각 중..."):
            try:
                # 세션 메시지를 LangChain 메시지 형식으로 변환
                from langchain_core.messages import HumanMessage, AIMessage
                
                chat_history = []
                for msg in st.session_state.messages:
                    if msg["role"] == "user":
                        chat_history.append(HumanMessage(content=msg["content"]))
                    elif msg["role"] == "assistant":
                        chat_history.append(AIMessage(content=msg["content"]))
                
                # LangGraph 실행 (대화 히스토리 포함)
                result = st.session_state.graph.invoke({
                    "question": user_input,
                    "chat_history": chat_history,  # 이전 대화 히스토리 전달
                    "easy_mode": easy_mode,
                    "context": [],
                    "answer": "",
                    "sources": []
                })
                
                # 답변 표시
                st.markdown(result["answer"])
                
                # 소스 정보 표시
                if result.get("sources"):
                    with st.expander("📚 참고 문서"):
                        for i, source in enumerate(result["sources"], 1):
                            st.caption(f"{i}. {source['source']}")
                            st.text(source['content'])
                
                # 봇 메시지 저장
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result.get("sources", [])
                })
                
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"죄송합니다. 오류가 발생했습니다: {e}"
                })

# 푸터
st.divider()
st.caption("💡 Tip: Shift+Enter로 줄바꿈, Enter로 전송")
