from math import gcd

class Solution:
    def fractionAddition(self, expression: str) -> str:
        # Turn subtraction into addition of negative fractions.
        # Example:
        # "-1/2+1/3-1/4"
        # becomes
        # "+-1/2+1/3+-1/4"
        terms = expression.replace("-", "+-").split("+")

        numerator = 0
        denominator = 1

        for term in terms:
            if not term:
                continue

            num, den = map(int, term.split("/"))

            # a/b + c/d = (a*d + c*b) / (b*d)
            numerator = numerator * den + num * denominator
            denominator = denominator * den

            # Reduce as we go
            common = gcd(abs(numerator), denominator)
            numerator //= common
            denominator //= common

        return f"{numerator}/{denominator}"
