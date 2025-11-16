def peak_element(arr):
    n=len(arr)
    if n==1: return 0
    if arr[0]>arr[1]:return arr[0]
    if arr[n-1]>arr[n-2]: return arr[n-1]
    lo,hi=0,len(arr)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]:
            return arr[mid]
        elif arr[mid]>arr[mid-1]:
            lo=mid+1
        elif arr[mid]>arr[mid+1]:
            hi=mid-1

def main():
    arr=[1,2,3,8,3,2,1]
    print(peak_element(arr))
main()