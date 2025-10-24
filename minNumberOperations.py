class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        last=0
        pre=0
        for i in target:
            if i>last:
                pre+=i-last 
            last=i 
        return pre
