---
# 선형 탐색 (Linear Search)

## 전문 설명
처음부터 끝까지 순서대로 확인하며 값을 찾는 가장 단순한 탐색 방법이다. 시간복잡도는 O(n)이다.

## 쉬운 설명
줄을 서서 한 사람씩 얼굴을 확인하며 찾는 방식이다. 단순하지만 오래 걸릴 수 있다.

## 실생활 비유
교실에서 친구를 찾을 때, 앞자리부터 **한 명씩** 살펴보는 것과 같다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
nums = [4, 2, 9, 1]

def linear_search(arr, target):
    for i, x in enumerate(arr):
        if x == target:
            return i
    return -1

print(linear_search(nums, 9))  # 2
```

## 언제 사용하나요?
- 데이터가 작거나, 정렬되어 있지 않을 때
- 구현을 최대한 간단히 하고 싶을 때

---
