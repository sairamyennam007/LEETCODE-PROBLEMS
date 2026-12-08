class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        lt=[0]*(max(nums)+1)
        res=[]
        for num in nums:
            lt[num]+=1
        l=0
        for i in range(len(lt)):
            while lt[i]>=1:
               nums[l]=i
               l+=1
               lt[i]-=1
                
