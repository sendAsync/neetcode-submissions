class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for i, s in enumerate(strs):
            sorted_s = str(sorted(s))
            groups[sorted_s].append(s)
        return [l for _,l in groups.items()]