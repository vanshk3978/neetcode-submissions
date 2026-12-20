class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a=list()
        for i in range(len(nums)):
            for j in range(1,len(nums)):
                if i!=j:
                    x=nums[i]+nums[j]
                    if x==target:
                        a.extend([i,j])
                        return a
                        break   
            