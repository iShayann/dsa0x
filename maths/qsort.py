
"""
picking a pivot
bring smallers on the left of pivot 
bring largers on the right of pivot

"""




def partition(arr,low,high):
    pivot=arr[low]
    i=low
    j=high
    while i<j:
        while arr[i]<=pivot and i<high:
            i+=1
        while arr[j]>pivot and j>low:
            j-=1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]
    return j

def quicksort(arr,low,high):
    if low<high:
        pidx=partition(arr,low,high)
        quicksort(arr,low,pidx-1)
        quicksort(arr,pidx+1,high)

def main():
    arr=[4,6,2,5,7,9,1,3]
    print(arr)
    quicksort(arr,0,len(arr)-1)
    print(arr)
main()