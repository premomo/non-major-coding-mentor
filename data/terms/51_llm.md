---
# 대형 언어 모델 (LLM, Large Language Model)

## 전문 설명
사람의 글을 많이 학습해서, 문맥에 맞는 다음 단어(토큰)를 예측하며 문장을 생성하는 인공지능 모델이다.

## 쉬운 설명
엄청 많은 책을 읽고 ‘다음에 어떤 말이 자연스러운지’ 맞히는 똑똑한 자동완성 친구라고 보면 된다.

## 실생활 비유
전화 상담사가 매뉴얼을 다 외운 뒤, 질문을 들으면 가장 그럴듯한 답변을 즉석에서 만들어주는 것과 비슷하다.

## 간단한 코드 예시
```python
def fake_llm(prompt: str) -> str:
    # 실제 LLM 대신 '그럴듯한 답'을 흉내내는 함수
    return f"[답변] '{prompt}'에 대해 핵심만 말하면 ..."

def solution(user_question: str) -> str:
    # 단계 1: 프롬프트 만들기
    prompt = f"질문: {user_question}\n답:"
    # 단계 2: 모델(여기서는 fake_llm)로 응답 생성
    return fake_llm(prompt)

print(solution("파이썬 리스트는 뭐야?"))
```

## 언제 사용하나요?
챗봇, 문서 요약, 글쓰기 보조, 코드 설명/리뷰, RAG 기반 질의응답 같은 ‘텍스트를 이해하고 생성’하는 문제에 쓴다.

---
