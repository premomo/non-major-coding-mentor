---
# 트리 (Tree)

## 전문 설명
계층 구조를 표현하는 그래프의 한 종류로, 보통 루트(root)에서 시작해 부모-자식 관계로 뻗는다(사이클 없음).

## 쉬운 설명
가족 족보처럼 **위에서 아래로 가지가 갈라지는** 구조다.

## 실생활 비유
컴퓨터 폴더 구조(폴더 안에 폴더/파일)가 트리의 대표 예시다.

## 간단한 코드 예시
```python
# 파이썬 예제
# 파이썬 예제
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root = Node(1, Node(2), Node(3))
print(root.left.val)  # 2
```

## 언제 사용하나요?
- 계층 구조(폴더, 조직도, HTML DOM) 표현
- 이진트리/힙/세그먼트 트리 등 다양한 알고리즘 문제

---
