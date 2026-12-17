class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # BRUTE FORCE

        # maxi = 0
        # for i in range(len(prices)):
        #     for j in range(i+1, len(prices)):
        #         curr = prices[j]-prices[i]
        #         maxi = max(maxi, curr)
        # return max(maxi, 0)

        left, right = 0, 0
        max_profit = 0
        while left<=right and right < len(prices):
            curr_profit = prices[right]-prices[left]
            max_profit = max(max_profit, curr_profit)
            
            if curr_profit<0:
                left+=1
            else:
                right+=1

        return max(max_profit, 0)
