# 실수 19: 중복 원소 처리(집합으로 바꾸면 안 되는 문제)

## 설명
중복 개수가 중요한데 `set()`으로 바꿔 중복이 사라지는 실수.

## 왜 틀렸나?
예: 빈도 기반 문제에서 `set`은 개수를 잃어버린다.

## 올바른 방법
```python
# 나쁜 예
arr = [1, 1, 2, 2, 2]
arr = list(set(arr))  # [1,2]로 축소 -> 정보 손실

# 좋은 예: Counter로 빈도 유지
from collections import Counter
cnt = Counter(arr)
print(cnt[2])  # 3
```

## 주의사항
“개수/빈도”가 핵심이면 `set` 대신 `Counter` 또는 딕셔너리 카운팅을 쓴다.

---
