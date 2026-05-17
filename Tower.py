class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:

        if query_row == 0:
            return float(1) if poured > 0 else float(0)
        else:
            full_glasses = query_row * (query_row + 1) // 2

            if poured <= full_glasses:
                return float(0)
            else:
                remaining = poured - full_glasses

                if query_row == 1 or (0 < query_glass < query_row):
                    factor = 0.5
                else:
                    factor = 0.25

                fullness = remaining * factor

                if fullness >= 1:
                    return float(1)
                else:
                    return fullness



def fun(i: int, j: int) -> float:
    if i == 1:
        return 0.5

    if j == 0 or j == i:
        return 1 / pow(2, i)


    return (fun(i - 1, j - 1) + fun(i - 1, j)) / 2



n = 25
row = 6
col = 1

print(fun(row, col))
print(fun(row, col) * (n - (row * (row + 1)//2)))

#print(Solution().champagneTower(n, row, column))