class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        l = 0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[i], nums[l] = nums[l], nums[i]
                l+=1
        return nums


def main():
    sol = Solution()
    print(sol.moveZeroes([1,0,2,0,3,4]))

if __name__ == "__main__":
    main()