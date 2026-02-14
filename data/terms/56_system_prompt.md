---
# 시스템 프롬프트 (System Prompt)

## 전문 설명
대화형 API에서 모델의 역할/규칙을 강하게 지정하는 최상위 지시문이다(예: ‘너는 코딩 멘토다’, ‘JSON만 출력해라’).

## 쉬운 설명
모델에게 ‘기본 성격과 규칙’을 미리 정해주는 첫 안내문이다.

## 실생활 비유
학원 첫날 ‘수업 규칙’을 공지하는 것과 비슷하다.

## 간단한 코드 예시
```python
def make_messages(user_text: str):
    messages = [
        {"role": "system", "content": "너는 비전공자 코딩 멘토다. 답은 단계별로, 쉬운 말로."},
        {"role": "user", "content": user_text},
    ]
    return messages

print(make_messages("for문이 뭐야?"))
```

## 언제 사용하나요?
출력 형식 고정(JSON/마크다운), 톤&매너 통일, 안전 규칙 적용 등 ‘일관된 멘토봇 성격’을 만들 때 사용한다.

---
