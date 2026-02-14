---
# 카운터 (Counter)

## 전문 설명
요소의 개수를 세는 해시 기반 자료구조다. 파이썬에서는 `collections.Counter`가 제공된다.

## 쉬운 설명
투표함처럼, 항목이 나오면 해당 칸의 숫자를 **1씩 올리는** 도구다.

## 실생활 비유
과일을 세어보면 '사과 3개, 바나나 1개'처럼 종류별 개수를 세는 것과 같다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
from collections import Counter
items = ["apple", "banana", "apple"]
c = Counter(items)
print(c)             # Counter({'apple': 2, 'banana': 1})
print(c["apple"])    # 2
print(c.most_common(1))  # [('apple', 2)]
```

## 언제 사용하나요?
- 빈도 기반 문제(가장 많이 나온 문자/숫자)
- 아나그램 검사, 투표 집계, 통계 요약 등

---
