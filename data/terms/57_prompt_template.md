---
# 프롬프트 템플릿 (Prompt Template)

## 전문 설명
변수(사용자 질문, 검색된 문서, 규칙 등)를 끼워 넣어 매번 같은 구조의 프롬프트를 생성하는 틀이다.

## 쉬운 설명
빈칸이 있는 ‘답변 양식’에 필요한 내용만 채워 넣는 것이다.

## 실생활 비유
학교 숙제 양식(제목/목표/과정/결론)에 따라 내용을 채우는 것과 같다.

## 간단한 코드 예시
```python
TEMPLATE = """너는 코딩 멘토다.
[문서 근거]
{context}

[질문]
{question}

[답변 규칙]
- 3단계로 설명
- 마지막에 한 줄 요약
"""

def build(question: str, context: str) -> str:
    return TEMPLATE.format(question=question, context=context)

print(build("리스트 컴프리헨션이 뭐야?", "리스트를 한 줄로 만드는 문법이다."))
```

## 언제 사용하나요?
RAG에서 ‘검색 결과(context)’와 ‘질문(question)’을 결합할 때, 또는 답변 형식을 표준화할 때 사용한다.

---
