def partition(arr,low,high):
    pivot=arr[low]
    i,j=low,high
    while i<j:
        while arr[i]<=pivot and i<high:
            i+=1
        while arr[j]>pivot and j>low:
            j-=1
        if i <j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[j],arr[low]=arr[low],arr[j]
    return j

def quicksort(arr,low,high):
    n=len(arr)
    if low<high:
        pidx=partition(arr,low,high)
        quicksort(arr,low,pidx-1)
        quicksort(arr,pidx+1,high)
def main():
    arr=[1,2,4,0,-1]
    quicksort(arr,0,4)
    print(arr)
main()


