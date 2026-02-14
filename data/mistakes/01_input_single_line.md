# 실수 1: 입력을 한 줄만 읽고 끝내버림

## 설명
여러 줄 입력(여러 테스트케이스, 여러 행의 배열 등)을 요구하는데 `input()` 한 번만 호출하고 로직을 진행하는 실수.

## 왜 틀렸나?
문제는 N개의 줄/값을 기대하는데 실제로는 1줄만 읽으니 데이터가 부족해지고, 결과가 틀리거나 런타임 에러가 난다.

## 올바른 방법
```python
# 나쁜 예: N줄이 필요한데 1줄만 읽음
n = int(input())
arr = list(map(int, input().split()))  # 사실 n줄이 들어오면 여기서 끝남

# 좋은 예: N줄을 정확히 읽기
import sys
input = sys.stdin.readline

n = int(input())
arr = []
for _ in range(n):
    arr.append(int(input()))
```

## 주의사항
문제의 입력 예시/설명을 보고 “몇 줄을 읽어야 하는지” 먼저 체크하고 구현을 시작한다.

---
