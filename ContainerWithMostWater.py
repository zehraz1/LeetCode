class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        #pointers
        i = 0
        j = len(height) - 1

        res = 0

        while i != j:
            area = (j-i) * min(height[i], height[j])
            if res < area:
                res = area
            
            if (height[i]>height[j]):
                j -= 1

            else:
                i+=1

        return res


def main():
    sol = Solution()
    print(sol.maxArea([1,8,6,2,5,4,8,3,7]))

if __name__ == "__main__":
    main()