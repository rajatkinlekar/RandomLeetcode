def exp(a: int, b: int) -> int:
    if b == 0:
        return 1

    res = exp(a, b // 2)
    answer = res ** 2

    if b % 2 != 0:
        answer *= a

    return answer

ans = exp(2, 3)

print(ans)