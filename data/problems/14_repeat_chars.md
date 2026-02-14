---
# 문제 14: 문자 하나를 n번 반복하기

## 문제 설명
문자열 s와 정수 n이 주어진다. s의 각 문자를 n번씩 늘려서 새 문자열을 만든다.

## 입력 예시
```
입력: s="ab", n=3
출력: "aaabbb"
```

## 쉬운 풀이
1) 결과를 담을 리스트를 만든다.
2) 각 문자 ch에 대해 `ch * n`을 결과 리스트에 추가한다.
3) 마지막에 `join`으로 합친다.

## 코드 (Python)
```python
def solution(s, n):
    parts = []
    for ch in s:
        parts.append(ch * n)
    result = "".join(parts)
    return result

```

## 핵심 개념
- 사용한 자료구조: 리스트, 문자열
- 알고리즘: 반복문 + join
- 시간복잡도: O(n)

## 주의사항
문자열을 루프에서 `+=`로 계속 붙이면 느려질 수 있다. 리스트에 모아 `join`이 안전하다.

---
