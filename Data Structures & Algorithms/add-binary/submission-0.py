class Solution:
    def addBinary(self, a: str, b: str) -> str:
        carry = 0
        a_ind = len(a) - 1
        b_ind = len(b) - 1

        res = []

        while a_ind >= 0 or b_ind >= 0 or carry:
            a_digit = 0
            b_digit = 0

            if a_ind >= 0:
                a_digit = int(a[a_ind])

            if b_ind >= 0:
                b_digit = int(b[b_ind])

            total = a_digit + b_digit + carry

            res.append(str(total % 2))
            carry = total // 2

            a_ind -= 1
            b_ind -= 1

        return "".join(reversed(res))