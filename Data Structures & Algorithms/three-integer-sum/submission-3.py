class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        a = 0
        left = a+1
        right = len(nums)-1

        res = []

        while a<len(nums):
            if nums[a]>0: break

            while left<right:
                if nums[left] + nums[right] + nums[a] < 0:
                    left+=1
                elif nums[left] + nums[right] + nums[a] > 0:
                    right-=1
                else:
                    res.append([nums[a], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left-1] and left<right:
                        left += 1
            a+=1
            while a<len(nums) and nums[a] == nums[a-1]:
                a+=1
            left = a+1
            right = len(nums)-1
            
        
        return res
            

            
