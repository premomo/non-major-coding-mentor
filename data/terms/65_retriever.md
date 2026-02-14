---
# 리트리버 (Retriever)

## 전문 설명
질문과 가장 관련 있는 문서/청크를 찾아오는 구성요소다(예: 벡터 검색, BM25, 하이브리드 검색).

## 쉬운 설명
질문을 받으면 ‘관련 자료’를 찾아오는 검색 담당자다.

## 실생활 비유
도서관 사서가 질문을 듣고 관련 책을 몇 권 골라서 가져다주는 것과 같다.

## 간단한 코드 예시
```python
def keyword_retriever(question: str, chunks: list[str], k: int = 2) -> list[str]:
    scored = []
    q_words = set(question.split())
    for c in chunks:
        score = sum(1 for w in q_words if w in c)
        scored.append((score, c))
    scored.sort(reverse=True, key=lambda x: x[0])
    return [c for score, c in scored[:k] if score > 0]

chunks = ["리스트는 순서가 있다", "딕셔너리는 key-value", "스택은 LIFO"]
print(keyword_retriever("리스트 순서", chunks))
```

## 언제 사용하나요?
RAG에서 ‘어떤 문서를 LLM에게 붙여 줄지’ 결정하는 핵심 모듈이다.

---
