class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdict= {}
        tdict= {}
        for a in s:
            if a.isalnum() and a not in sdict:
                sdict[a]=1
            elif a.isalnum() and a in sdict:
                sdict[a]+=1
        for a in t:
            if a.isalnum() and a not in tdict:
                tdict[a]=1
            elif a.isalnum() and a in tdict:
                tdict[a]+=1
        if len(s)>len(t):
            for key in sdict:
                if key not in tdict:
                    return False
                elif sdict[key]!=tdict[key]:
                    return False
            return True
        else:
            for key in tdict:
                if key not in sdict:
                    return False
                elif sdict[key]!=tdict[key]:
                    return False
            return True