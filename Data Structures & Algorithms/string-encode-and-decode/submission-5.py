class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            ans += str(len(s))
            ans += "#"
            ans += s
        return ans

    def decode(self, s: str) -> List[str]:
        ans = []
        left = 0
        right = 0
        while left <= len(s) - 1:
            while s[right] != "#":
                right += 1
            length = int(s[left:right])
            left = right + 1
            right = left + length
            ans.append(s[left:right])
            left = right
        return ans