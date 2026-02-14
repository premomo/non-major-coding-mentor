# 실수 16: 인덱스 범위 체크 누락(IndexError)

## 설명
`arr[i+1]`, `arr[-1]` 등을 접근하면서 i의 범위를 확인하지 않는 실수.

## 왜 틀렸나?
경계에서 `IndexError`가 나거나, 논리적으로 잘못된 값을 참조한다.

## 올바른 방법
```python
# 나쁜 예
for i in range(len(arr)):
    if arr[i] < arr[i+1]:  # i가 마지막이면 터짐
        pass

# 좋은 예
for i in range(len(arr) - 1):
    if arr[i] < arr[i+1]:
        pass
```

## 주의사항
“i+1 / i-1” 접근이 있으면 루프 범위를 먼저 조정한다.

---
