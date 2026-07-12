class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left = 1 
        right = max(piles)

        while left < right:
            k = (left + right) // 2
            hours_needed = 0

            for pile in piles: 
                hours_needed += (pile + k - 1) // k

            if hours_needed <= h: 
                right = k
            else: 
                left = k + 1

        return left 
