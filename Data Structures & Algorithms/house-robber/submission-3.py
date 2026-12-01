class Solution:
    def rob(self, nums: List[int]) -> int:
        # RECURSIVE
        # if not nums: return 0
        # if len(nums) < 3: return max(nums)
        # res = 0
        # for i in range(len(nums)):
        #     robs = self.rob(nums[:max(0,i-1)]) + nums[i] + self.rob(nums[i+2:])
        #     not_robs = self.rob(nums[:i]) + self.rob(nums[i+1:])
        #     res = max(robs, not_robs)
        # return res

        #BOTTOM UP
        if len(nums)<3: return max(nums)

        robs = [0 for _ in range(len(nums))]
        res = 0
        robs[0] = nums[0]
        robs[1] = max(nums[:2])
        
        for i in range(2,len(nums)):
            robs[i] = max(robs[i-2] + nums[i], robs[i-1])
            res = max(res, robs[i])
        return res
        