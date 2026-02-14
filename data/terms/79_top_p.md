---
# Top-p (Nucleus Sampling)

## 전문 설명
확률이 높은 후보들을 누적 확률 p가 될 때까지 모아 그 안에서만 샘플링하는 방법이다. 너무 희귀한 단어를 배제해 품질을 안정화한다.

## 쉬운 설명
가능성이 높은 후보 몇 개만 모아 그중에서 고르는 방식이다.

## 실생활 비유
시험 답을 찍을 때, ‘그럴듯한 보기’만 남겨 놓고 그중에서 고르는 것과 같다.

## 간단한 코드 예시
```python
import random

def top_p_sample(options, probs, p=0.9):
    pairs = sorted(zip(options, probs), key=lambda x: x[1], reverse=True)

    kept = []
    cum = 0.0
    for opt, pr in pairs:
        kept.append((opt, pr))
        cum += pr
        if cum >= p:
            break

    total = sum(pr for _, pr in kept)
    r = random.random() * total
    cum2 = 0.0
    for opt, pr in kept:
        cum2 += pr
        if r <= cum2:
            return opt, kept

options = ["A", "B", "C", "D"]
probs   = [0.55, 0.25, 0.15, 0.05]

print(top_p_sample(options, probs, p=0.8)[0])
```

## 언제 사용하나요?
생성 결과가 너무 엉뚱해지는 걸 줄이면서도, 다양성은 어느 정도 유지하고 싶을 때 사용한다.

---
