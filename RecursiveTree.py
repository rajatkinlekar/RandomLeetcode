def solve(s: str, n: int, i: int, l: list[str]) -> None:
    if i == n:
        l.append(s)
        return

    if s[-1] == 'a':
        solve(s + 'b', n, i + 1, l)
        solve(s + 'c', n, i + 1, l)
    elif s[-1] == 'b':
        solve(s + 'a', n, i + 1, l)
        solve(s + 'c', n, i + 1, l)
    else:
        solve(s + 'a', n, i + 1, l)
        solve(s + 'b', n, i + 1, l)

def fun(s, c, i, list):

    n = len(s)

    if i == n:
        list.append(c)
        return

    if i < n - 1:
        fun(s, c + s[i] + " ", i + 1, list)
        fun(s, c + s[i], i + 1, list)
    else:
        fun(s, c + s[i], i + 1, list)


s = "abcd"
list = []
fun(s, "", 0, list)
print(list)