---
# 문제 26: FizzBuzz 리스트 만들기

## 문제 설명
정수 n이 주어지면 1부터 n까지 보면서
- 3의 배수는 'Fizz'
- 5의 배수는 'Buzz'
- 15의 배수는 'FizzBuzz'
- 그 외는 숫자(문자열)
을 리스트로 만들어 반환한다.

## 입력 예시
```
입력: n=5
출력: ['1', '2', 'Fizz', '4', 'Buzz']
```

## 쉬운 풀이
1) 1부터 n까지 반복한다.
2) 15의 배수 조건을 먼저 검사한다(3과 5를 동시에 만족하니까).
3) 해당하는 문자열을 결과 리스트에 넣는다.

## 코드 (Python)
```python
def solution(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

```

## 핵심 개념
- 사용한 자료구조: 리스트
- 알고리즘: 반복문 + 조건문
- 시간복잡도: O(n)

## 주의사항
조건 순서를 잘못 두면 15의 배수가 'Fizz'로만 처리될 수 있다. (15 먼저!)

---
