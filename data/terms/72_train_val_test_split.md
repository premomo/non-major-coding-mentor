---
# 학습/검증/테스트 분리 (Train/Validation/Test Split)

## 전문 설명
데이터를 학습용(train), 튜닝/검증용(val), 최종 평가용(test)으로 나누는 방식이다. 과적합을 막고 성능을 공정하게 평가한다.

## 쉬운 설명
연습 문제(학습), 모의고사(검증), 실전 시험(테스트)으로 나누는 것과 같다.

## 실생활 비유
연습 문제를 외우면 실력 착각이 생기니, 처음 보는 문제(테스트)로 최종 점검하는 것과 같은 이유다.

## 간단한 코드 예시
```python
def split(data, train_ratio=0.7, val_ratio=0.15):
    n = len(data)
    train_end = int(n * train_ratio)
    val_end = int(n * (train_ratio + val_ratio))
    train = data[:train_end]
    val = data[train_end:val_end]
    test = data[val_end:]
    return train, val, test

data = list(range(10))
train, val, test = split(data)
print("train:", train, "val:", val, "test:", test)
```

## 언제 사용하나요?
모델 성능을 ‘공정하게’ 측정하고, 하이퍼파라미터(학습률 등)를 조정할 때 필수로 사용한다.

---
