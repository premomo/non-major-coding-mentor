---
# 토큰화 (Tokenization)

## 전문 설명
텍스트를 토큰(조각)으로 분해하는 과정이다. 모델마다 토큰화 규칙이 달라 같은 문장도 토큰 수가 달라질 수 있다.

## 쉬운 설명
문장을 ‘조각조각 잘라서’ 컴퓨터가 먹기 쉽게 만드는 과정이다.

## 실생활 비유
김밥을 한 입 크기로 썰어야 먹기 편한 것처럼, 글도 한 입 크기로 썰어야 모델이 처리하기 쉽다.

## 간단한 코드 예시
```python
def word_tokenize(text: str):
    # 아주 단순한 '단어 토큰화' (실제 LLM 토크나이저와는 다름)
    return text.strip().split()

def char_tokenize(text: str):
    # 문자 단위 토큰화
    return list(text.strip())

s = "Hello world"
print(word_tokenize(s))  # ['Hello', 'world']
print(char_tokenize(s))  # ['H','e','l','l','o',' ','w','o','r','l','d']
```

## 언제 사용하나요?
토큰 수를 줄이기 위한 프롬프트 최적화, 한국어/영어 혼합 텍스트 처리, RAG 청킹 전략을 잡을 때 중요하다.

---
