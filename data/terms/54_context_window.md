---
# 컨텍스트 윈도우 (Context Window)

## 전문 설명
모델이 한 번에 ‘기억하고 참고할 수 있는’ 입력 토큰의 최대 길이이다. 이 한도를 넘으면 앞부분이 잘리거나 에러가 난다.

## 쉬운 설명
모델이 한 번에 볼 수 있는 ‘메모장 크기’라고 생각하면 된다. 메모장이 작으면 중요한 내용을 못 본다.

## 실생활 비유
작은 책상에서는 책을 한 권만 펼칠 수 있고, 큰 책상에서는 여러 권을 펼칠 수 있는 것과 같다.

## 간단한 코드 예시
```python
def trim_to_max_words(text: str, max_words: int) -> str:
    words = text.split()
    if len(words) <= max_words:
        return text
    # 마지막 max_words만 남김(상황에 따라 앞/뒤 선택)
    return " ".join(words[-max_words:])

long_text = " ".join([f"단어{i}" for i in range(1, 21)])
print("원본:", long_text)
print("잘린 결과:", trim_to_max_words(long_text, max_words=8))
```

## 언제 사용하나요?
대화가 길어질 때 이전 메시지를 요약하거나, RAG로 가져올 문서량을 조절할 때 사용한다.

---
