def fun(n):
    k = 15

    while k > 0:

        val = n - pow(10, k)

        if val >= 0:
            p = k // 3

            l = k
            m = p

            factor = 0

            while l > 3:
                val1 = pow(10, l)
                val2 = pow(10, l - 3)
                fact = m - 1
                factor += fact * (val1 - val2)

                l -= 3
                m -= 1

            val = factor + (val + 1) * p
            return val

        k -= 3

    return 0


n = 1004590

print(fun(n))
