---
# 문제 28: 점수로 등급 만들기

## 문제 설명
0~100 점수 score가 주어진다. 90 이상 A, 80 이상 B, 70 이상 C, 60 이상 D, 그 미만 F를 반환한다.

## 입력 예시
```
입력: score=83
출력: "B"
```

## 쉬운 풀이
1) 큰 조건부터 순서대로 검사한다.
2) 해당되는 등급을 반환한다.
3) 마지막은 F로 처리한다.

## 코드 (Python)
```python
def solution(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

```

## 핵심 개념
- 사용한 자료구조: 정수
- 알고리즘: 조건문(구간 판정)
- 시간복잡도: O(1)

## 주의사항
조건을 작은 것부터 검사하면 항상 먼저 걸려서 틀린 등급이 나올 수 있다. (큰 구간부터!)

---
