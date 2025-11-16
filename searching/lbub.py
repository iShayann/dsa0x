def lb(cards,query):
    lo,hi,ans=0,len(cards)-1,len(cards)
    #lb(4)..smallest index such that arr[mid]>-x
    #say mid is at 8
    #we have found one bt we need smaller 
    #so move leftwards 
    #right=mid-1
    while lo<=hi:
        mid=(lo+hi)//2
        if cards[mid]>=query:
            ans=mid
            hi=mid-1
        else:
            lo=mid+1
    return ans
def ub(cards,query):
    #ub(4)..greatest index such that arr[mid]>x
    #say mid is at 8
    #we have found one bt we need smaller 
    #so move leftwards 
    #right=mid-1
    lo,hi,ans=0,len(cards)-1,len(cards)
    while lo<=hi:
        mid=(lo+hi)//2
        if cards[mid]>query:
            ans=mid
            hi=mid-1
        else:
            lo=mid+1
    return ans

def main():
    cards=[1,2,3,5,7,8,9,10,11]
    query=7
    print(ub(cards,query))
main()



"""
lower bound smallest number such that 
arr[mid]>=x
upper bound arr[mid]>x
"""