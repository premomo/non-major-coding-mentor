# 실수 4: `sys.stdin.readline()` 사용 시 개행 처리 실수

## 설명
`readline()`은 끝에 `\n`이 붙을 수 있는데, 이를 고려하지 않고 문자열 비교/처리를 하는 실수.

## 왜 틀렸나?
예를 들어 `s == "YES"` 비교가 실패하거나, `int()` 변환은 되더라도 문자열 조작이 꼬일 수 있다.

## 올바른 방법
```python
# 나쁜 예
import sys
s = sys.stdin.readline()
if s == "YES":
    print("OK")

# 좋은 예
import sys
s = sys.stdin.readline().strip()
if s == "YES":
    print("OK")
```

## 주의사항
문자열 입력은 기본적으로 `.strip()` 또는 `.rstrip()`을 습관화한다(공백이 의미 있는 문제는 예외).

---
