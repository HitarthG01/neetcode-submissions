class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        sig_dict={}
        ret_list=[]

        for word in strs:
            signature=str(sorted(word))
            sig_dict.setdefault(signature,[]).append(word)
        
        for words in sig_dict.values():
            ret_list.append(words)

        return ret_list