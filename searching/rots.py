#searching in rotated array
def rots(arr,x):
    lo,hi=0,len(arr)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]==x:
            return mid
        """
        left half is sorted 
        """
        if arr[lo]<=arr[mid]:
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
    arr=[7,8,9,1,2,3,4,5,6]
    x=5
    print(rots(arr,x))
main()