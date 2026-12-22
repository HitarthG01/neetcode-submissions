class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq_dict={}
        for num in nums:
            freq_dict.setdefault(num,0)
            freq_dict[num]=freq_dict[num]+1
        
        freq=[[] for x in range(len(nums)+1)]

        for key,value in freq_dict.items():
            freq[value].append(key)

        out=[]

        for sub in range(len(freq)-1, -1, -1):
            for num in freq[sub]:
                out.append(num)
                if len(out)==k:
                    return out