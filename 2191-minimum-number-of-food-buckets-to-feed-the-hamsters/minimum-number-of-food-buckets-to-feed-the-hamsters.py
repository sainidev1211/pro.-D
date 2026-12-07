class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr=list(hamsters)
        n=len(arr)
        c=0
        for i in range(len(arr)):
            if arr[i]=='H':
                if i>0 and arr[i-1]=='E':
                    continue
                if i<n-1:
                    if arr[i+1]!='H':
                        arr[i+1]='E'
                    elif i>0 and arr[i-1]!='H':
                        arr[i-1]='E'
                    else:
                        return -1
                    c+=1
                elif i>0:
                    if arr[i-1]!='H':
                        arr[i-1]='E'
                    elif i<n-1 and arr[i+1]!='H':
                        arr[i+1]='E'
                    else:
                        return -1
                    c+=1
                else:
                    return -1
        return c
                

        
        