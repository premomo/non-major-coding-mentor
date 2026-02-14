---
# 리랭커 (Reranker)

## 전문 설명
리트리버가 가져온 후보 문서들을 더 정교한 기준으로 다시 점수화해 순서를 재정렬하는 모델/로직이다.

## 쉬운 설명
검색 결과를 ‘한 번 더 검사해서’ 진짜 관련 있는 걸 위로 올리는 심사관이다.

## 실생활 비유
면접 1차에서 후보를 뽑고, 2차에서 더 꼼꼼히 평가해 최종 순위를 매기는 것과 같다.

## 간단한 코드 예시
```python
def rerank(question: str, candidates: list[str]) -> list[str]:
    # 아주 단순한 리랭킹: 질문에 포함된 단어가 더 많이 들어간 문서를 위로
    q = question.split()
    def score(doc: str) -> int:
        return sum(doc.count(w) for w in q)
    return sorted(candidates, key=score, reverse=True)

cands = ["리스트는 순서가 있다", "리스트는 인덱스로 접근", "스택은 LIFO"]
print(rerank("리스트 인덱스", cands))
```

## 언제 사용하나요?
RAG에서 ‘가져온 문서가 애매할 때’ 정답 근거를 더 정확히 올리고 싶을 때 사용한다.

---
