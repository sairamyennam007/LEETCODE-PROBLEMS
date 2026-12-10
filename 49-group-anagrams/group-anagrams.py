class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d=defaultdict(list)
        for n in strs:
            ki="".join(sorted(n))
            d[ki].append(n)
        return d.values()
        
         