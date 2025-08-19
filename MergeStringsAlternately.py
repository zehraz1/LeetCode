class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        
        """
        Input: word1 = "abcd", word2 = "pq"
        Output: "apbqcd"
        Explanation: Notice that as word1 is longer, "cd" is appended to the end.
        word1:  a   b   c   d
        word2:    p   q 
        merged: a p b q c   d
        """
        result = []
        i=0
        while (len(word1)> i or i<len(word2)):
            if len(word1)>i:
                result.append(word1[i])
            if(len(word2)>i):
                result.append(word2[i])
            i+=1
        return "".join(result)
            
def main():
    sol = Solution()
    print(sol.mergeAlternately("abcd", "pq"))
    
if __name__ == "__main__":
    main()
    
        