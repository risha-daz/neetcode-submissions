class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 1
        # freqs = [0 for _ in range(0,26)]
        freqs = defaultdict(int)
        freqs[s[0]] = 1
        res = 0
        while right<=len(s):
            
            if (right-left) - max(freqs.values()) <= k:
                res = max(res, (right-left))
                try:
                    freqs[s[right]] += 1
                except:
                    pass
                right += 1

            else:
                freqs[s[left]] -= 1
                left += 1

            
        return res

