class Solution:
    def maxDiff(self, num: int) -> int:
        s = str(num)

        # Max: remap the first digit that is not already 9.
        y = None
        for c in s:
            if c != '9':
                y = c
                break
        new1 = s.replace(y, '9') if y else s

        # Min: cannot introduce a leading zero.
        # If the leading digit is not 1, remap it to 1.
        # If it is already 1, remap the first later digit that is not
        # 0 or 1 to 0. Skipping 0 matters: replacing 0 with 0 is a no-op,
        # and replacing 1 would also change the leading 1.
        if s[0] != '1':
            new2 = s.replace(s[0], '1')
        else:
            y = None
            for c in s:
                if c != '0' and c != '1':
                    y = c
                    break
            new2 = s.replace(y, '0') if y else s

        return int(new1) - int(new2)
