---
# 벡터 데이터베이스 (Vector Database)

## 전문 설명
임베딩 벡터를 저장하고, 유사한 벡터를 빠르게 검색(Nearest Neighbor Search)하는 DB/엔진이다.

## 쉬운 설명
문서를 ‘숫자 좌표’로 저장해두고, 비슷한 문서를 빠르게 찾아주는 창고다.

## 실생활 비유
도서관에서 책을 ‘주제 좌표’로 정리해 두면, 비슷한 주제 책을 금방 찾는 것과 같다.

## 간단한 코드 예시
```python
# 미니 '벡터 DB' 흉내: (문서, 벡터) 저장 후 코사인으로 top-1 검색
def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = (sum(x*x for x in a)) ** 0.5
    nb = (sum(x*x for x in b)) ** 0.5
    return dot / (na * nb)

docs = [
    ("파이썬 리스트", [1.0, 0.9]),
    ("노동법 연차",   [0.2, 0.1]),
    ("파이썬 딕셔너리",[0.9, 1.0]),
]

query_vec = [0.95, 0.95]
best = max(docs, key=lambda item: cosine(item[1], query_vec))
print("가장 유사한 문서:", best[0])
```

## 언제 사용하나요?
RAG에서 지식베이스 문서를 임베딩으로 저장하고, 질문과 비슷한 문서를 빠르게 찾는 데 사용한다.

---
