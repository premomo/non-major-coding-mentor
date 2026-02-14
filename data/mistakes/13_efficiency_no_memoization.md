# 실수 13: 중복 계산(같은 값 재계산)으로 시간 초과

## 설명
DP/메모이제이션 없이 재귀로 같은 부분 문제를 계속 푸는 실수.

## 왜 틀렸나?
겹치는 계산이 폭발적으로 늘어 O(2^N)처럼 커질 수 있다.

## 올바른 방법
```python
# 나쁜 예: 피보나치
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

# 좋은 예: 메모이제이션
from functools import lru_cache

@lru_cache(None)
def fib2(n):
    if n <= 1:
        return n
    return fib2(n-1) + fib2(n-2)
```

## 주의사항
“같은 상태를 반복 계산한다” 싶으면 DP/캐시를 의심한다.

---
