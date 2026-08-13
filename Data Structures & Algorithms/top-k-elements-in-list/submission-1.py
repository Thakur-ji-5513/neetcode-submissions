class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = []
        #frq mapped
        mapp = {}
        for num in nums:
            mapp[num] = mapp.get(num,0) + 1
        
        # place based on freq
        freq = [[] for _ in range(len(nums) + 1)]
        for num,f in mapp.items():
            freq[f].append(num)

        #making the ans
        for i in reversed(freq):
            if i:
                for num in i:
                    ans.append(num)
            if len(ans) == k:
                return ans
        return ans
