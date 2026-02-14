# 실수 5: 테스트케이스(T) 루프를 빼먹거나 반대로 처리함

## 설명
첫 줄에 T가 있는데 T를 데이터로 착각하거나, T번 반복해야 하는데 한 번만 풀어버리는 실수.

## 왜 틀렸나?
입력 소비(consume)가 어긋나서 다음 입력이 잘못 읽히고 결과도 전부 틀어진다.

## 올바른 방법
```python
# 나쁜 예: T를 무시
t = int(input())
n = int(input())  # 사실 이 줄은 1번째 테스트케이스의 값인데...

# 좋은 예
import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    # solve one test case
    print(n * 2)
```

## 주의사항
입력 맨 앞에 T가 보이면 “문제는 여러 번 실행된다”라고 인식하고 구조부터 만든다.

---
