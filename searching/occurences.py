def lb(arr,query):
    lo,hi,ans=0,len(arr)-1,len(arr)
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]>=query:
            ans=mid
            hi=mid-1
        else:
            lo=mid+1
    return ans
def ub(arr,query):
    lo,hi,ans=0,len(arr)-1,len(arr)
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]>query:
            ans=mid
            hi=mid-1
        else:
            lo=mid+1
    return ans
def main():
    arr=[1,2,3,3,3,5,5,7]
    query=3
    print(f"First occurence of {query} is {lb(arr,query)}")
    print(f"Last occurence of {query} is {ub(arr,query)-1}")
    print(f"{query} occurs {ub(arr,query)-lb(arr,query)} times")
main()