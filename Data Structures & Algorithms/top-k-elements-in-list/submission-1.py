class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = defaultdict(int)
        L=[]
        for i in nums:
            ans[i]+=1
        for i in range(k):
            max_val=max(ans,key=ans.get)
            L.append(max_val)
            ans.pop(max_val)
        return L