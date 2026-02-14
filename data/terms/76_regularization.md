---
# 정규화 (Regularization)

## 전문 설명
모델이 너무 복잡해지지 않도록 제약(벌점)을 주어 과적합을 줄이는 기법이다(L1/L2, 드롭아웃 등).

## 쉬운 설명
모델이 ‘외우기’로 치우치지 않게, 적당히 단순하게 유지하는 안전장치다.

## 실생활 비유
글을 쓸 때 장황해지지 않게 ‘문장 길이 제한’을 두면 핵심만 쓰게 되는 것과 비슷하다.

## 간단한 코드 예시
```python
def loss_with_l2(mse_loss: float, weights: list[float], lam: float = 0.01) -> float:
    l2 = sum(w*w for w in weights)
    return mse_loss + lam * l2

mse_loss = 0.5
weights = [2.0, -1.0, 0.5]
print(loss_with_l2(mse_loss, weights, lam=0.1))
```

## 언제 사용하나요?
과적합이 의심될 때(학습 성능↑, 검증 성능↓), 모델을 더 일반화시키기 위해 사용한다.

---
