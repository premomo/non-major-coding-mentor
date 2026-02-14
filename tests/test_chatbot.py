import time
try:
    import pytest
except ImportError:
    # pytest가 없는 환경(직접 실행 등)을 대응하기 위한 더미 데코레이터
    class pytest:
        @staticmethod
        def fixture(scope=None): return lambda f: f
        class mark:
            @staticmethod
            def parametrize(argnames, argvalues): return lambda f: f
        @staticmethod
        def fail(msg): raise Exception(msg)

from src.langraph_bot import create_graph
from src.config import Config

# 테스트 케이스 정의 (질문, 예상 키워드 리스트)
# 키워드가 비어있는 경우는 무의미한 질문에 대한 대응을 테스트함
TEST_CASES = [
    ("스택이 뭐야?", ["스택", "LIFO", "접시"]),
    ("배열과 리스트의 차이는?", ["배열", "리스트"]),
    ("재귀 함수가 뭐야?", ["재귀", "자기"]),
    ("큐 설명해줘", ["큐", "FIFO", "줄"]),
    ("동적 프로그래밍이 뭐야?", ["동적", "작은"]),
    ("RAG가 뭐야?", ["RAG", "검색"]),
    ("정렬 알고리즘 중 뭐가 빨라?", ["정렬", "복잡도"]),
    ("asdfqwer", []),  # 무의미한 질문
    ("시간 복잡도 Big-O가 뭐야?", ["Big-O", "최악"]),
    ("해시맵 설명해줘", ["해시", "키"]),
]

@pytest.fixture(scope="module")
def bot_graph():
    """LangGraph 봇 그래프 초기화 픽스처"""
    Config.validate()
    return create_graph()

@pytest.mark.parametrize("question, keywords", TEST_CASES)
def test_chatbot_individual_question(bot_graph, question, keywords):
    """각 질문에 대한 챗봇의 응답 시간과 키워드 포함 여부를 테스트합니다."""
    start_time = time.time()
    
    try:
        # LangGraph 실행
        result = bot_graph.invoke({
            "question": question,
            "chat_history": [],
            "easy_mode": True,
            "context": [],
            "answer": "",
            "sources": []
        })
        
        end_time = time.time()
        duration = end_time - start_time
        answer = result.get("answer", "")
        
        # 1. 응답 시간 기록 (출력용)
        # 2. 키워드 포함 여부 확인 (keywords가 있을 때만)
        if keywords:
            missing_keywords = [kw for kw in keywords if kw.lower() not in answer.lower()]
            assert not missing_keywords, f"키워드 누락: {missing_keywords}"
        
        # 통과 메시지 출력 (pytest -s 옵션 사용 시 보임)
        print(f"\nPASSED: 질문 '{question}' - {duration:.1f}초")
        
    except Exception as e:
        pytest.fail(f"FAILED: 질문 '{question}' - 에러 발생: {e}")

if __name__ == "__main__":
    # 직접 실행 시 리포트 형식으로 출력
    print("🚀 챗봇 자동 테스트 시작 (10개 질문)\n")
    graph = create_graph()
    Config.validate()
    
    total_start = time.time()
    results = []
    
    for question, keywords in TEST_CASES:
        start = time.time()
        try:
            res = graph.invoke({
                "question": question,
                "chat_history": [],
                "easy_mode": True,
                "context": [],
                "answer": "",
                "sources": []
            })
            duration = time.time() - start
            answer = res.get("answer", "")
            
            if keywords:
                missing = [kw for kw in keywords if kw.lower() not in answer.lower()]
                if not missing:
                    status = f"PASSED: 질문 ({question[:15]}...) - {duration:.1f}초"
                else:
                    status = f"FAILED: 질문 ({question[:15]}...) - 키워드 누락 {missing}"
            else:
                status = f"PASSED: 질문 ({question[:15]}...) - {duration:.1f}초 (무의미한 질문)"
            
            results.append(status)
            print(status)
        except Exception as e:
            status = f"FAILED: 질문 ({question[:15]}...) - 에러 발생: {e}"
            results.append(status)
            print(status)
            
    total_duration = time.time() - total_start
    print(f"\n{'='*50}")
    print(f"테스트 완료: 총 소요 시간 {total_duration:.1f}초")
    print(f"{'='*50}")
