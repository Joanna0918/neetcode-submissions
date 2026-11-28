class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        l = 0
        res = 0

        for r in range(len(s)):
            count[s[r]] += 1
            mostFreq = max(count.values())

            while r - l + 1 - mostFreq > k:
                count[s[l]] -= 1
                l += 1

                # Recalculate the actual maximum frequency
                mostFreq = max(count.values())

            res = max(res, r - l + 1)
        return res