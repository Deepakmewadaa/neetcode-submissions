class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        while l<=r and r<=max(piles):
            mid = (l+r)//2

            time = 0
            for i in range(len(piles)):
                time += -(-piles[i]//mid)
            if time > h:
                l = mid + 1
            if time <= h :
                r = mid - 1
        # print(l, r, mid)
        return l