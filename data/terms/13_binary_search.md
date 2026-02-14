---
# 이진 탐색 (Binary Search)

## 전문 설명
정렬된 배열에서 중간값을 기준으로 탐색 범위를 절반씩 줄여가며 값을 찾는 방법이다. 시간복잡도는 O(log n)이다.

## 쉬운 설명
책을 찾을 때 가운데쯤을 펴서, 더 앞/뒤를 보고 **반씩 줄여** 찾는 방법이다.

## 실생활 비유
사전에서 단어를 찾을 때, 중간 근처를 펼쳐서 '앞쪽이네/뒤쪽이네' 하면서 빨리 좁혀가는 방식이다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
nums = [1, 3, 5, 7, 9]

def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(binary_search(nums, 7))  # 3
```

## 언제 사용하나요?
- 데이터가 **정렬되어 있고**, 빠르게 찾고 싶을 때
- '최소/최대 조건을 만족하는 값'을 찾는 파라메트릭 서치에도 활용

---
