---
# 문제 7: 두 수의 합이 목표값인지 확인

## 문제 설명
정수 배열과 목표값 target이 주어진다. 서로 다른 두 수를 골라 합이 target이 되는 쌍이 있으면 True, 없으면 False를 반환한다.

## 입력 예시
```
입력: arr=[2, 7, 11, 15], target=9
출력: True
```

## 쉬운 풀이
1) 지금까지 본 숫자들을 `set`에 저장한다.
2) 현재 숫자 x를 볼 때, 필요한 값은 `target - x`이다.
3) 그 값이 set에 이미 있으면 쌍을 찾은 것이다.

## 코드 (Python)
```python
def solution(arr, target):
    # 단계 1: 이미 본 숫자 모아두기
    seen = set()
    # 단계 2: 한 번 훑으면서 필요한 값이 있었는지 확인
    for x in arr:
        need = target - x
        if need in seen:
            return True
        seen.add(x)
    return False

```

## 핵심 개념
- 사용한 자료구조: 집합(set)
- 알고리즘: 해시 기반 탐색
- 시간복잡도: O(n)

## 주의사항
이중 for문으로 모든 쌍을 찾으면 O(n^2)라 느릴 수 있다. 존재 여부만 보면 set을 활용하는 게 빠르다.

---
