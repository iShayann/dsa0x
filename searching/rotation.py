def rot_s(arr,x):
    lo,hi=0,len(arr)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]==x:
            return mid
        
        if arr[lo]<=mid:
            if arr[lo]<=x<=arr[mid]:
                hi=mid-1
            else:
                lo=mid+1
        else:
            if arr[mid]<=x<=arr[hi]:
                lo=mid+1
            else:
                hi=mid-1

def main():
    arr=[6,7,1,2,3,4,5]
    x=3
    print(rot_s(arr,x))
main()