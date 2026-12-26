class Solution:
    def toggleLightBulbs(self, a: List[int]) -> List[int]:
        return sorted(k for k,f in Counter(a).items() if f&1)