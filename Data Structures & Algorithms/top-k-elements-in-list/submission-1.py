class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        l = {}
        for x in nums:
            l[x]=l.get(x,0)+1

        o=sorted(l, key=l.get, reverse=True)
        return o[:k]
        
                    

              
        