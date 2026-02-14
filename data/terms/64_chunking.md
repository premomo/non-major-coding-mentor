---
# 청킹 (Chunking)

## 전문 설명
긴 문서를 적당한 길이의 조각(청크)으로 나눠 저장/검색하는 기법이다. 청크 크기에 따라 검색 품질이 크게 달라진다.

## 쉬운 설명
긴 글을 ‘한 덩어리’로 두지 않고, 읽기 좋은 ‘조각’으로 자르는 것이다.

## 실생활 비유
긴 김밥 한 줄을 통째로 먹기 힘드니 한 입 크기로 잘라 먹는 것과 비슷하다.

## 간단한 코드 예시
```python
def chunk_text(text: str, chunk_size: int = 40) -> list[str]:
    # 아주 단순한 글자 수 기반 청킹
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks

doc = "파이썬 리스트는 여러 값을 순서대로 저장한다. 인덱스로 접근할 수 있다. 반복문으로 순회할 수 있다."
print(chunk_text(doc, chunk_size=25))
```

## 언제 사용하나요?
RAG 지식베이스 구축 시 문서를 벡터 DB에 넣기 전에, 검색이 잘 되도록 문서를 나눌 때 사용한다.

---
