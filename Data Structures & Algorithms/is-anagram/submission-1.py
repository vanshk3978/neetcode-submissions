class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        x=sorted(s)
        y=sorted(t)
        count=0
        if len(x)!=len(y):
            return False
        else:
            for i in range(len(x)):
                if x[i]==y[i]:
                    count+=1 
            if count==len(x):
                return True
            else:
                return False
