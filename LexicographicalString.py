class Solution:
    def generateString(self, str1: str, str2: str) -> str:

        n = len(str1)
        m = len(str2)

        if m == 1:
            ans = ""
            for i in range(n):
                if str1[i] == 'T':
                    ans += str2[0]
                else:
                    ans = ans + "a" if str2[0] != "a" else ans + "b"

            return ans

        if n == 1:
            ch = str1[0]

            if ch == 'T':
                return str2
            else:
                ans = "a" * m

                if ans == str2:
                    return ans[:m - 1] + "b"

                return ans

        i, j = 0, 1

        c = 0 if str1[0] == 'F' else 1

        while j < n:

            if str1[j] == 'T':
                if str1[i] == 'T':
                    l = j - i + 1

                    # 2 Ts exists at a distance <= m
                    if l <= m:
                        t = m - j + i

                        t1 = str2[:t]
                        t2 = str2[j - i:]

                        if t1 != t2:
                            return ""

                    i = j
                else:
                    i = j

                c += 1

            j += 1


        if c == 0:
            ans = "a" * (m + n - 1)

            k = len(ans)

            if ans == str2:
                return ans[:k - 1] + "b"


            return ans
        else:
            ans = [''] * (m + n - 1)
            i = 0

            # fill all the substrings for 'Ts'
            while i < n:
                if str1[i] == 'T':

                    j = 0

                    while j < m:
                        ans[i + j] = str2[j]
                        j += 1



                i += 1

            # fill all Fs
            i = 0

            while i < n:
                if i == len(ans) - 1:
                    print("lol")
                if str1[i] == 'F':
                    if i == 0:
                        str = "a" * m

                        if str == str2:
                            str =  str[:m - 1] + "b"

                        j = 0

                        while j < m:
                            if ans[i + j] != '':
                                break

                            ans[i + j] = str[j]
                            j += 1

                    else:

                        test_str1 = "#"
                        test_str2 = "#"

                        if i - m + 1 >= 0:

                            test_str1 = "".join(ans[i - m + 1:i])

                            if ans[i] != '':
                                if test_str1 + ans[i] == str2 and ans[i - m + 1] == 'F':
                                    return ""

                        if i + m <= n:
                            test_str2 = "".join(ans[i + 1: i + m])

                            if ans[i] != '':
                                if ans[i] + test_str2 == str2:
                                    return ""
                                else:
                                    i += 1
                                    continue


                        p1 = test_str1[len(test_str1) - 1] if len(test_str1) > 0 else "#"
                        p2 = test_str2[0] if len(test_str2) > 0 else "#"
                        p3 = p1 + 'a' + p2

                        if ans[i] == '':
                            if test_str1 + "a" == str2 or "a" + test_str2 == str2 or (str1[i - 1] == 'F' and p3 == str2):
                                ans[i] = "b"
                            else:
                                ans[i] = "a"



                i += 1



        final_ans =  "".join(ans)

        if len(final_ans) < len(ans):
            k = len(final_ans)
            diff = len(ans) - k

            if final_ans[k - m + 1:] + "a" == str2:
                ch = "b"
            else:
                ch = "a"

            for i in range(diff):
                final_ans += ch

        return final_ans

str1 = "TTFFF"
str2 = "bb"

print(Solution().generateString(str1, str2))
