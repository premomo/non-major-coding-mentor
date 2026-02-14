# 실수 11: 매번 리스트에서 `in`으로 찾기(선형 탐색 남발)

## 설명
존재 여부를 수천~수백만 번 확인하면서 리스트에 `x in arr`를 반복하는 실수.

## 왜 틀렸나?
리스트의 `in`은 O(N)이라 반복되면 O(N^2)로 터진다(시간 초과).

## 올바른 방법
```python
# 나쁜 예
arr = list(range(100000))
queries = list(range(100000))
cnt = 0
for x in queries:
    if x in arr:     # 매번 O(N)
        cnt += 1

# 좋은 예: set으로 O(1) 평균
arr_set = set(arr)
cnt = 0
for x in queries:
    if x in arr_set:
        cnt += 1
```

## 주의사항
“존재 체크/중복 제거/교집합”은 리스트보다 `set`이 기본 선택이다.

---
