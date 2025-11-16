"""

S T A Y  H A R D 

"""


"""Selection Sort
-select minimums
-swap them with first 
"""

# def bubblesort(arr):
#     n=len(arr)
#     for i in range(n-1):
#         for j in range(n-1-i):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
    



# def main():
#     arr=[1,2,3,0,1,9]
#     bubblesort(arr)
#     print(arr)
# main()


def partition(arr,low,high):
    pivot=arr[low]
    i,j=low,high
    while i<j:
        while i<high and arr[i]<=pivot:
            i+=1
        while j>low and arr[j]>=pivot:
            j-=1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[i],arr[low]=arr[low],arr[i]
    return j
def quicksort(arr,low,high):
    if low<=high:
        pidx=partition(arr,low,high)
        quicksort(arr,low,pidx-1)
        quicksort(arr,pidx+1,high)
def main():
    arr=[1,2,3,4,0,9,-1]
    print(arr)
    quicksort(arr,0,len(arr)-1)
    print(arr)
main()








# def sort(arr):
#     n=len(arr)
#     for i in range(0,n-1):
#         min=arr[i]
#         for j in range(i,n):
#             if arr[j]<min:
#                 min=arr[j]
#         arr[i],arr[min]=arr[min],arr[i]

# def main():
#     arr=[1,2,0,9]
#     sort(arr)
#     print(arr)
# main()

# def sort(arr):
#     n=len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#                 swapped=True
#         if not swapped:
#             break
# def main():
#     arr=[1,2,0,9,0]
#     sort(arr)
#     print(arr)
# main()

# def sort(arr):
#     n=len(arr)
#     """
#     n-2th index coz last index is swapped"""
#     for i in range(0,n-1):
#         min=i
#         for j in range(i,n):
#             if arr[j]<arr[min]:min=j
#         arr[i],arr[min]=arr[min],arr[i]

# def main():
#     arr=[1,2,4,0,9,1,2]
#     sort(arr)
#     print(arr)
# main()

"""BUBBLE SORT"""
# def bubblesort(a):
#     n=len(a)
#     for i in range(n-1,0,-1):
#         for j in range (0,i):
#             if a[j]>a[j+1]:
#                 a[j],a[j+1]=a[j+1],a[j]
#                 swapped=True
#         if not swapped:
#             break;
#     return a;

# def main():
#     arr=[1,2,3,0,2,9]
#     bubblesort(arr)
#     print(arr)
# main()



"""
QUICKSORT
"""

# def partition(arr,low,high):
#     pivot=arr[low]
#     i,j=low,high
#     while i<j:
#         while i<=high and arr[i]<=pivot:
#             i+=1
#         while  j>=low and arr[j]>pivot:
#             j-=1
#         if i<j:
#             arr[i],arr[j]=arr[j],arr[i]
#     arr[low],arr[j]=arr[j],arr[low]
#     return j
# def quicksort(arr,low,high):
#     if low<high:
#         pidx=partition(arr,low,high)
#         quicksort(arr,low,pidx-1)
#         quicksort(arr,pidx+1,high)
# def main():
#     arr=[1,2,0,9,1,2,4]
#     quicksort(arr,0,len(arr)-1)
#     print(arr)
# main()



# def partition(arr,low,high):
#     pivot=arr[high]
#     i,j=low,high



# def quicksort(arr,low,high):
#     if low<high:
#         pidx=partition(arr,low,high)
#         quicksort(arr,low,pidx-1)
#         quicksort(arr,pidx+1,high)

# def main():
#     arr=[1,2,9,0]
# main()