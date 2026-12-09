class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        emptydic = {}
        for i in strs:
            sort = "".join(sorted(i))
            if sort in emptydic:
                emptydic[sort].append(i)
            else:
                emptydic[sort] = [i]
        return list(emptydic.values())