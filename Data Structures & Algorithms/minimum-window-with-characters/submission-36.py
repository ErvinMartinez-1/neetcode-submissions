class Solution:
    def minWindow(self, s: str, t: str) -> str:
        nS, nT = len(s), len(t)
        if nT > nS:
            return ""
        have, need = {}, {}

        for c in t:
            need[c] = need.get(c, 0) + 1
        
        numHave, numNeed = 0, nT
        l = r = 0
        shortest = float("infinity")
        indexes = [-1, -1]
        for r in range(nS):
            if s[r] in need:
                have[s[r]] = have.get(s[r], 0) + 1
                if have[s[r]] <= need[s[r]]:
                    numHave += 1
            while numHave == numNeed:
                currLen = r - l + 1
                if currLen < shortest:
                    shortest = currLen
                    indexes = [l, r+1]
                if s[l] in need:
                    have[s[l]] -= 1
                    if have[s[l]] < need[s[l]]:
                        numHave -= 1
                l += 1
        return "" if shortest == float("infinity") else s[indexes[0]: indexes[1]]
