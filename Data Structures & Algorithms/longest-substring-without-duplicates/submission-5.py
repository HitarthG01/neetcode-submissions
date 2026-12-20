class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left=0
        max_len=0
        unique=set()

        for index,word in enumerate(s):
            if word not in unique:
                unique.add(word)
                if max_len<=len(unique):
                    max_len=len(unique)

            else:
                while word in unique:
                    unique.remove(s[left])
                    left=left+1
                unique.add(word)
        
        return max_len
            

                

