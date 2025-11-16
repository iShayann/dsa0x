
# def s_s(arr):
#     n=len(arr)
#     for i in range(0,n-1):
#         min=i
#         for j in range(i,n):
#             if arr[j]<arr[min]:
#                 min=j
#         arr[min],arr[i]=arr[i],arr[min]

# def b_s(arr):
#     n=len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#                 swapped=True
#         if not swapped:break


# def partition(arr,low,high):
#     pivot=arr[low]
#     i,j=low,high
#     while i<j:
#         while arr[i]<=pivot and i<high:
#             i+=1
#         while arr[j]>pivot and j>low:
#             j-=1
#         if i<j:
#             arr[i],arr[j]=arr[j],arr[i]
#     arr[low],arr[j]=arr[j],arr[low]
#     return j 
# def quicksort(arr,low,high):
#     if low<high:
#         pidx=partition(arr,low,high)
#         quicksort(arr,pidx-1,low)
#         quicksort(arr,pidx+1,high)


# def main():
#     arr=[1,2,3,4,-1,0,1]
#     quicksort(arr,0,len(arr)-1)
#     print(arr)
# main()


def selsort(arr):
    n=len(arr)
    for i in range(n):
        for j in range()


def main():
    arr=[1,2,3,9,0,8]
main()