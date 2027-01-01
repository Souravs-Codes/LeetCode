class Solution(object):
    def check(self, nums):
        gnums = nums + nums
        n = len(nums)

        for i in range(n):
            sortd = True

            for j in range(i, i+n-1):
                if gnums[j] > gnums[j+1]:
                    sortd = False
                    break

            if sortd:
                return True

        return False


