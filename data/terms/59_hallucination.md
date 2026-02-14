---
# 환각 (Hallucination)

## 전문 설명
LLM이 사실과 다른 내용을 그럴듯하게 만들어 내는 현상이다. 특히 근거 문서가 없거나 질문이 모호할 때 발생한다.

## 쉬운 설명
모르면 ‘모른다’고 해야 하는데, 모델이 아는 척하고 지어내는 것이다.

## 실생활 비유
기억이 가물가물한데도 확신하며 말하는 사람과 비슷하다.

## 간단한 코드 예시
```python
def answer_with_citation(answer: str, sources: list[str]) -> str:
    if not sources:
        return "근거 문서가 없어서 확답하기 어려워요. 관련 문서를 추가로 주세요."
    return answer + "\n\n근거: " + ", ".join(sources)

print(answer_with_citation("리스트는 순서가 있는 자료구조다.", ["python docs"]))
```

## 언제 사용하나요?
RAG에서 근거를 붙이거나, 불확실한 경우 추가 질문을 유도해 ‘지어내기’를 줄일 때 중요하다.

---
