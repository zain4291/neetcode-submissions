class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = defaultdict(list)
        for s in strs:
            newS = ''.join(sorted(s))
            anag[newS].append(s)
        return list(anag.values())