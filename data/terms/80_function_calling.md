---
# 함수 호출 (Function Calling)

## 전문 설명
모델이 ‘도구/함수’를 선택해 호출하고, 그 결과를 바탕으로 답을 구성하는 패턴이다(예: 계산기, DB 조회, 검색).

## 쉬운 설명
모델이 말만 하는 게 아니라, 필요하면 ‘계산기/검색기’를 직접 쓰게 만드는 방식이다.

## 실생활 비유
학생이 선생님에게 답하기 전에 계산기를 두드리고, 그 결과로 답을 말하는 것과 같다.

## 간단한 코드 예시
```python
def tool_add(a: int, b: int) -> int:
    return a + b

TOOLS = {
    "add": tool_add
}

def agent(question: str) -> str:
    # 아주 단순한 규칙 기반 '도구 선택'
    if question.startswith("add "):
        _, x, y = question.split()
        result = TOOLS["add"](int(x), int(y))
        return f"도구 호출 결과: {result}"
    return "이 질문은 도구 없이 답할게요."

print(agent("add 3 5"))
```

## 언제 사용하나요?
RAG(검색), 계산, 파일/DB 조회, 일정 확인 등 ‘외부 정보가 꼭 필요한 멘토봇’에서 사용한다.

---
