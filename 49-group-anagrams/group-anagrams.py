class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d={}
        for n in strs:
            key="".join(sorted(n))
            if key not in d:
               d[key]=[]
            d[key].append(n)
        return d.values()
           
        
         