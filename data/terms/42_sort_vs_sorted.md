---
# 정렬 (sort vs sorted)

## 전문 설명
`list.sort()`는 리스트 **자체를** 정렬하고 None을 반환한다. `sorted()`는 어떤 iterable이든 받아 **새 리스트**를 반환한다.

## 쉬운 설명
`sort`는 원래 상자를 **정리해버리고**, `sorted`는 복사해서 **새 상자**를 정리해준다.

## 실생활 비유
방 청소를 할 때, 원래 방을 바로 정리하는 게 `sort`, 방을 복제한 다음 복제방만 정리하는 게 `sorted` 느낌이다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
nums = [3, 1, 2]
a = nums
nums.sort()
print(nums)  # [1, 2, 3]

nums2 = [3, 1, 2]
new_nums = sorted(nums2)
print(nums2)    # [3, 1, 2]
print(new_nums) # [1, 2, 3]
```

## 언제 사용하나요?
- 원본을 바꿔도 되면 `sort()` (메모리 절약)
- 원본을 유지해야 하면 `sorted()`

---
