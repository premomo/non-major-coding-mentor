---
# 문제 12: 모음 개수 세기

## 문제 설명
영어 소문자 문자열에서 a,e,i,o,u 모음이 몇 개인지 센다.

## 입력 예시
```
입력: "education"
출력: 5
```

## 쉬운 풀이
1) 모음 집합(vowels)을 만든다.
2) 문자열을 한 글자씩 보면서 모음이면 카운트를 올린다.
3) 카운트를 반환한다.

## 코드 (Python)
```python
def solution(s):
    vowels = set("aeiou")
    cnt = 0
    for ch in s:
        if ch in vowels:
            cnt += 1
    return cnt

```

## 핵심 개념
- 사용한 자료구조: 집합(set)
- 알고리즘: 반복문 + 포함 검사
- 시간복잡도: O(n)

## 주의사항
모음 리스트를 매번 만들지 말고 set으로 만들어 `in` 검사를 빠르게 한다.

---
