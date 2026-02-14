---
# 문제 23: 소수 판별

## 문제 설명
정수 n이 소수(1과 자기 자신만으로 나누어 떨어지는 수)인지 확인한다. 소수면 True, 아니면 False.

## 입력 예시
```
입력: n=29
출력: True
```

## 쉬운 풀이
1) 1 이하는 소수가 아니다.
2) 2부터 √n까지 나눠보면 된다.
3) 한 번이라도 나누어 떨어지면 소수가 아니다.

## 코드 (Python)
```python
def solution(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # 단계: 3부터 sqrt(n)까지 홀수만 검사
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

```

## 핵심 개념
- 사용한 자료구조: 정수
- 알고리즘: 약수 검사
- 시간복잡도: O(sqrt(n))

## 주의사항
2부터 n-1까지 전부 나누면 느리다. √n까지만 보면 충분하다는 점을 기억한다.

---
