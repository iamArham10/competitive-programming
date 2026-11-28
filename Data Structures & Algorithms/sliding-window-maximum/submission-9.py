class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        result = []

        for j in range(len(nums)):
            while dq and nums[j] >= nums[dq[-1]]:
                dq.pop()
            
            dq.append(j)

            left = j - k + 1
            # if curr max is the left one we drop it because we movin.
            if dq[0] < left:
                dq.popleft()

            # if window is correct
            if left >= 0:
                result.append(nums[dq[0]])
        
        return result







        