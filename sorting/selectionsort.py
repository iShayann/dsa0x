
def selectionsort(arr):
    n=len(arr)
    for i in range(0,n-1):
        min=i
        for j in range(i,n):
            if arr[j]<arr[min]:
                min=j
        arr[i],arr[min]=arr[min],arr[i]
def main():
    arr=[2,3,9,0]
    selectionsort(arr)
    print(arr)
main()