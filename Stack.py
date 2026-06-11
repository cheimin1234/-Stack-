def is_balanced(expression):
    stack = []

    for char in expression:
        if char == '(':
            stack.append(char)

        elif char == ')':
            if not stack:
                return False
            stack.pop()

    return len(stack) == 0


expr = input("괄호 문자열 입력: ")

if is_balanced(expr):
    print("올바른 괄호입니다.")
else:
    print("올바르지 않은 괄호입니다.")
