---
# 스택 (Stack)

## 전문 설명
LIFO(Last-In, First-Out) 규칙을 따르는 자료구조다. 마지막에 넣은 것이 먼저 나온다.

## 쉬운 설명
접시를 쌓아두면 **맨 위 접시부터** 꺼내게 된다. 그게 스택이다.

## 실생활 비유
웹 브라우저의 **뒤로가기**는 방문 기록을 스택처럼 쌓아두고, 가장 최근 페이지부터 돌아간다.

## 간단한 코드 예시
```python
# 파이썬 예제
stack = []
stack.append("A")  # push
stack.append("B")
stack.append("C")
print(stack.pop())  # pop -> 'C'
print(stack)        # ['A', 'B']
```

## 언제 사용하나요?
- 되돌리기(Undo), 뒤로가기처럼 **최근 작업부터 되돌릴 때**
- 괄호 검사, DFS 같은 **깊이 우선 처리**에

---
