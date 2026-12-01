class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)<4: return max(nums)

        def linear(nums):
            if len(nums)<3: return max(nums)

            robs = [0 for _ in range(len(nums))]
            res = 0
            robs[0] = nums[0]
            robs[1] = max(nums[:2])
            
            for i in range(2,len(nums)):
                robs[i] = max(robs[i-2] + nums[i], robs[i-1])
                res = max(res, robs[i])
            return res
        
        return max(linear(nums[1:]), linear(nums[:-1]))
        

            