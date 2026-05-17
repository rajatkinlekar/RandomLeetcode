from typing import List


def middleRemove(stack: List[int], n: int, c=0) -> List[int]:
    if c == n // 2:
        stack.pop()
        return stack

    e = stack.pop()
    new_stack = middleRemove(stack, n, c + 1)
    new_stack.append(e)

    return new_stack

def rev(stack: List[int]) -> None:
    if len(stack) == 0:
        return

    e = stack.pop()
    rev(stack)
    stack.insert(0, e)



l = [1, 2, 3, 4, 5]

print(rev(l))
print(l)