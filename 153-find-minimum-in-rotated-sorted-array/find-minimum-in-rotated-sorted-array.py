class Solution(object):
    def findMin(self, nums):
        low=0
        high= len(nums)-1
        if len(nums)==1:
            return nums[0]
        min= float('inf')
        while (low<high):
            if nums[low]<= nums[high]:
                return nums[low]
            mid = (low+high)//2
            if nums[mid] > nums[high]:
                low = mid+1
            else:
                high = mid
        return nums[low]

            

        