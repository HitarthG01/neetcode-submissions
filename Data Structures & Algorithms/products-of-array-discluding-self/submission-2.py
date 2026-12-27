class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        count=0
        r2l=[None for num in range(len(nums))]
        run_prod=1

        for back in range(len(nums)-1,-1,-1):
            r2l[back]=run_prod
            run_prod=nums[back]*run_prod         

        run_prod=1
        out=[]

        for num in range(len(nums)):
            out.append(run_prod*r2l[num])
            run_prod=nums[num]*run_prod
        
        return out