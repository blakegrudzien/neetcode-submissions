class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def check_num(check):
            curr = 0 
            d = 0
            for w in weights:
                
                curr+=w
                if curr > check:
                    d+=1
                    curr = w
            if d+1<=days:
                return True
            return False
        
        low = max(weights)
        high = sum(weights)
        best = high
        while low <=high:
            mid = (low+high)//2
            if check_num(mid):
                high = mid-1
                best = mid
            else:
                low = mid+1
        return best



        