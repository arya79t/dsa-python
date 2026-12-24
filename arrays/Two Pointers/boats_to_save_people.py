class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        left, right, c = 0, len(people)-1, 0

        while left<=right:
            if people[left]+people[right]<=limit: left+=1
            
            c+=1
            right-=1
        
        return c
