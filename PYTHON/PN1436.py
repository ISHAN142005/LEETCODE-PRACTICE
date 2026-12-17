class Solution(object):
    def destCity(self, paths):
        starts=set()
        for s,e in paths:
            starts.add(s)
        for s,e in paths:
            if e not in starts:
                return e
        