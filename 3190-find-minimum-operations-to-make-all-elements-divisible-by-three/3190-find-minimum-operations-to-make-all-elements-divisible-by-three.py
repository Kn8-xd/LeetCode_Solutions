class Solution:
    def minimumOperations(self,nums):
        c=0
        for x in nums:
            if x%3!=0:c+=1
        return c