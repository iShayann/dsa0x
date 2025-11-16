# def locate_cards(cards,query):
#     position=0
#     while position<len(cards):
#         if cards[position]==query:
#             return position
#         position+=1
# def main():
#     cards=[1,2,3,4,5]
#     query=3
#     print(locate_cards(cards,query))
# main()

"""
lower bound function also works for inserts at pos,insertion b4 duplicates"""
def lb(arr,x):
    lo,hi,ans=0,len(arr)-1,len(arr)
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]>=x:
            ans=mid
            hi=mid-1
        else:
            lo=mid+1
    return ans
"""
upper bound function can be used to insert after duplicates"""
def ub(arr,x):
    lo,hi,ans=0,len(arr)-1,len(arr)
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]>x:
            ans=mid
            hi=mid-1
        else:
            lo=mid+1
    return ans
"""
driver code"""
def main():
    arr=[1,2,2,2,4,7,7,9,9,9]
    x=7
    """
    first occurence=lower bound,last occurence=ub+1"""
    lbi=lb(arr,x)
    ubi=ub(arr,x)
    fo,lo=lbi,ubi-1
    """
    number of occurences =lo-fo"""
    occurrences=lo-fo+1
    print(fo,lo,occurrences)
main()
