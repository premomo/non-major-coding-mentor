---
# 손실함수 (Loss Function)

## 전문 설명
모델 예측과 정답의 차이를 숫자로 측정하는 함수다. 학습은 손실을 줄이는 방향으로 진행된다.

## 쉬운 설명
모델이 얼마나 틀렸는지 ‘벌점’을 매기는 계산식이다.

## 실생활 비유
다트 게임에서 과녁 중심에서 얼마나 멀리 벗어났는지 점수로 매기는 것과 같다.

## 간단한 코드 예시
```python
def mse(y_true, y_pred):
    # 평균 제곱 오차(Mean Squared Error)
    n = len(y_true)
    return sum((a-b)**2 for a, b in zip(y_true, y_pred)) / n

y_true = [3, 5, 2]
y_pred = [2, 5, 4]
print("MSE:", mse(y_true, y_pred))
```

## 언제 사용하나요?
학습 중 ‘좋아지고 있는지’를 측정할 때, 모델을 업데이트(경사하강법)할 때 사용한다.

---
