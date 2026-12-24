class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height)-1
        max_l, max_r = height[left], height[right]
        trapped=0

        while left<right:
            if max_l < max_r:
                left+=1
                max_l=max(height[left], max_l)
                trapped+= max_l - height[left] #or min(max_l , max_r)

            else: # height[left] > height[right]: 
                right-=1
                max_r=max(height[right], max_r)
                trapped+= max_r - height[right]
        
        return trapped
