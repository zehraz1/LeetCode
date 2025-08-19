class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str

        Example 1:
        Input: str1 = "ABCABC", str2 = "ABC"
        Output: "ABC"

        Example 2:
        Input: str1 = "ABABAB", str2 = "ABAB"
        Output: "AB"

        Example 3:
        Input: str1 = "LEET", str2 = "CODE"
        Output: ""
        """
        m = len(str1)
        n = len(str2)

        if (str1 + str2 != str2 + str1):
            return ""
        
        elif (m == n):
            return str1
        
        elif (m > n):
            return self.gcdOfStrings(str1[len(str2):], str2)
        
        elif (m < n):
            return self.gcdOfStrings(str2[len(str1):], str1)


def main():
    sol = Solution()
    print(sol.gcdOfStrings("ABCABC", "ABC"))

if __name__ == "__main__":
    main()