class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        prefix= [1]* len(nums)

        product = 1

        for i in range(len(nums)):
            prefix[i] = product
            product *= nums[i]
        
        suffix = [1] * len(nums)
        product = 1

        for i in range(len(nums)-1 , -1, -1):
            suffix[i] = product
            product *= nums[i]
        
        answer = []
        for i in range(len(nums)):
            answer.append(prefix[i]*suffix[i])
        
        return answer

