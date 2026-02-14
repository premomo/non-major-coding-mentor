---
# 파인튜닝 (Fine-tuning)

## 전문 설명
이미 학습된 모델을 특정 작업/도메인 데이터로 추가 학습해 성능을 높이는 방법이다.

## 쉬운 설명
기본 실력을 가진 모델을 ‘우리 문제에 맞게’ 추가로 훈련시키는 것이다.

## 실생활 비유
기본 영어 회화가 되는 사람에게 ‘병원 영어’만 따로 집중 과외시키는 것과 비슷하다.

## 간단한 코드 예시
```python
# 실제 파인튜닝은 GPU/딥러닝 프레임워크가 필요하지만,
# 개념만 간단히: '가중치'가 데이터에 맞게 조금씩 바뀐다.

weights = {"skill_python": 0.5, "skill_math": 0.5}

def fine_tune_on_data(weights, data_points):
    for topic in data_points:
        weights[topic] = min(1.0, weights.get(topic, 0.0) + 0.1)
    return weights

my_data = ["skill_python", "skill_python", "skill_python"]
print(fine_tune_on_data(weights, my_data))
```

## 언제 사용하나요?
일관된 톤/규칙, 사내 용어, 특정 형식(JSON) 출력 등 프롬프트만으로 부족할 때 ‘모델 자체를 맞춤’하려고 사용한다.

---
