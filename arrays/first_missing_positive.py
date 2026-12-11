#algorithm to place each no to corresponding index-1. Cyclic Sort
class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n,x=len(nums),0
        while x<n:
            if 1<=nums[x]<=n and nums[x]!=nums[nums[x]-1]:
                nums[nums[x]-1],nums[x]=nums[x],nums[nums[x]-1]
            else: x+=1
        
        for x in range(n):
            if nums[x]!=x+1: return x+1
        
        return n+1

#Using a set because it uses hashing to look up the value. instead of traditional membership operator in which takes linear time to search.
class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        s,n=set(nums),len(nums)

        for x in range(1,n+2):
            if x not in s: return x
        
        return n+1
