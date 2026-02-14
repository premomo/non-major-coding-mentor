---
# Temperature (샘플링 온도)

## 전문 설명
텍스트 생성에서 확률 분포의 ‘무작위성’을 조절하는 값이다. 낮으면 안정적/반복적, 높으면 창의적/랜덤해진다.

## 쉬운 설명
답을 얼마나 ‘모험적으로’ 고를지 정하는 다이얼이다.

## 실생활 비유
아이스크림 고를 때: 온도가 낮으면 항상 바닐라(안전), 높으면 매번 새로운 맛도 고르는 것과 비슷하다.

## 간단한 코드 예시
```python
import math, random

def softmax(logits):
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]
    s = sum(exps)
    return [e / s for e in exps]

def sample_with_temperature(options, logits, temperature=1.0):
    # temperature < 1: 더 확신 있게 / temperature > 1: 더 랜덤하게
    scaled = [x / temperature for x in logits]
    probs = softmax(scaled)

    r = random.random()
    cum = 0.0
    for opt, p in zip(options, probs):
        cum += p
        if r <= cum:
            return opt, probs
    return options[-1], probs

options = ["A", "B", "C"]
logits = [3.0, 2.0, 1.0]

print("low temp:", sample_with_temperature(options, logits, temperature=0.5)[0])
print("high temp:", sample_with_temperature(options, logits, temperature=2.0)[0])
```

## 언제 사용하나요?
챗봇 답변을 더 ‘정확/보수적으로’ 할지, 더 ‘다양/창의적으로’ 할지 조절할 때 사용한다.

---
