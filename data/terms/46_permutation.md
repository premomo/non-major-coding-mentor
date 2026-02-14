---
# 순열 (Permutation)

## 전문 설명
서로 다른 n개 중에서 r개를 **순서 있게** 나열하는 경우의 수/구성을 말한다. 파이썬에서는 `itertools.permutations`를 사용한다.

## 쉬운 설명
자리 배치처럼, 'A,B'와 'B,A'는 다른 경우다. 그게 순열이다.

## 실생활 비유
3명 중 2명을 뽑아 1등/2등을 정하면, 순서가 바뀌면 결과도 달라진다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
from itertools import permutations
items = ["A", "B", "C"]
print(list(permutations(items, 2)))
# [('A','B'), ('A','C'), ('B','A'), ...]
```

## 언제 사용하나요?
- 순서가 중요한 배치/경로 문제
- 완전탐색/백트래킹에서 후보를 나열할 때

---
