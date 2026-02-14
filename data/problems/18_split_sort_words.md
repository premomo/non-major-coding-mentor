---
# 문제 18: 단어 나누고 정렬하기

## 문제 설명
공백으로 구분된 문장이 주어진다. 단어들을 나눈 뒤 알파벳 순으로 정렬해 리스트로 반환한다.

## 입력 예시
```
입력: "pear apple banana"
출력: ['apple', 'banana', 'pear']
```

## 쉬운 풀이
1) `split()`으로 단어 리스트를 만든다.
2) `sorted()`로 정렬한다.
3) 정렬된 리스트를 반환한다.

## 코드 (Python)
```python
def solution(sentence):
    words = sentence.split()
    result = sorted(words)
    return result

```

## 핵심 개념
- 사용한 자료구조: 리스트
- 알고리즘: split + 정렬
- 시간복잡도: O(n log n)

## 주의사항
split()은 연속 공백도 잘 처리한다. 구분자가 다른 문제라면 `split(',')`처럼 명시해야 한다.

---
