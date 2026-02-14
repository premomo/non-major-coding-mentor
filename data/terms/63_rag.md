---
# RAG (Retrieval-Augmented Generation)

## 전문 설명
질문과 관련된 문서를 먼저 검색(Retrieval)한 뒤, 그 문서를 근거로 LLM이 답을 생성(Generation)하는 방식이다.

## 쉬운 설명
‘찾고(R) → 읽고(G) → 답하기’라고 생각하면 쉽다.

## 실생활 비유
시험 볼 때 기억만으로 답하지 않고, 책에서 해당 페이지를 찾아보고 답하는 것과 같다.

## 간단한 코드 예시
```python
def retrieve(question: str, docs: list[str]) -> str:
    # 아주 단순한 키워드 포함 검색(실제 RAG는 임베딩 검색을 자주 사용)
    for d in docs:
        if any(word in d for word in question.split()):
            return d
    return ""

def generate(question: str, context: str) -> str:
    if not context:
        return "관련 문서를 찾지 못했어요. 더 구체적으로 질문해 주세요."
    return f"문서 근거: {context}\n질문: {question}\n답: (근거를 바탕으로) ..."

def solution(question: str) -> str:
    docs = ["리스트는 순서가 있는 자료구조다.", "딕셔너리는 key-value로 저장한다."]
    ctx = retrieve(question, docs)
    return generate(question, ctx)

print(solution("리스트가 뭐야?"))
```

## 언제 사용하나요?
사내 문서/매뉴얼 기반 Q&A, 법률/규정 챗봇, 제품 FAQ 챗봇 등 ‘근거 기반 답변’에 쓴다.

---
