class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        last_char = ''
        char_count = 0
        for c in s:
            if c != last_char:
                if char_count == k:
                    return True
                last_char = c
                char_count = 1
            else:
                char_count += 1
        if char_count == k:
            return True
        return False
