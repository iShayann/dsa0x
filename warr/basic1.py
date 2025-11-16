

"""Array is a data strucuture that has got homogenous elements in contiguos 
memory locations"""

"""finding 2nd largest element"""

def l2(arr):
    n=len(arr)
    m1,m2=arr[0],arr[1]
    for i in range(2,n):
        if arr[i]>m1:
            m2=m1
            m1=arr[i]
        elif arr[i]<m1 and arr[i]>m2:
            m2=arr[i]

    return m2

def main():
    arr=[1,2,3,4,5]
    print(l2(arr))
main()













# def find_2nd_largest(arr):
#     n=len(arr)
#     largest,slargest=arr[0],-1
#     for i in range(1,n):
#         if arr[i]>largest:
#             slargest=largest
#             largest=arr[i]
#         elif arr[i]<largest and arr[i]>slargest:
#             slargest=arr[i]
#     return slargest
# def main():
#     arr=[1,9,0,8,7]
#     print(find_2nd_largest(arr))
# main()
    



# def max_2ele(arr):
#     n=len(arr)
#     largest,slargest=arr[0],-1
#     for i in range(1,n):
#         if arr[i]>largest:
#             slargest=largest
#             largest=arr[i]
#         elif arr[i]<largest and arr[i]>slargest:
#             slargest=arr[i]
#     return slargest
# def main():
#     arr=[1,9,8,2,0]
#     print(max_2ele(arr))
# main()

"""
checking if array is sorted
"""
#indexing
# def isSorted(arr):
#     for i in range(1,len(arr)):
#         if arr[i]<arr[i-1]:
#             return False
#     return True
# def main():
#     arr=[1,2,0,-1]
#     print(isSorted(arr))
# main()


# def isSorted(arr):
#     for i in range (1,len(arr)):
#         if arr[i]<arr[i-1]:
#             return False
#     return True
# def main():
#     arr=[0,1,2]
#     print(isSorted(arr))
# main()

"""
Removing duplicates from sorted array
"""

# def unique(arr):
#     # l=[]
#     # n=len(arr)
#     # for i in range(0,n):
#     #     if arr[i] not in l:
#     #         l.append(arr[i])
#     # return l
#     # l=set()
#     # for i in range(0,len(arr)):
#     #     l.add(arr[i])
#     # return l
#     i=0
#     n=len(arr)
#     for j in range(1,n):
#         if arr[j]!=arr[i]:
#             arr[i+1]=arr[j]
#             i+=1
#     return arr[:i+1]
# def main():
#     arr=[1,2,2,3,4,4,5]
#     res=unique(arr)
#     print(res)
# main()


# def remD(arr):
#     new=[]
#     lo,hi=0,len(arr)-1

#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]==arr[mid-1]:
#             hi=mid-1
#         elif arr[mid]==arr[mid+1]:
#             new.append(arr[mid])
#             lo=mid+1

# def removeDuplicates(arr):
#     # new=[]
#     # n=len(arr)
#     # for i in range(0,n):
#     #     if arr[i] not in new:
#     #         new.append(arr[i])
#     # return new
#     new=[arr[0]]
#     n=len(arr)
#     for i in range(1,n):
#         if arr[i]!=arr[i-1]:
#             new.append(arr[i])
#     return new

# def main():
#     arr=[0,1,1,2,3]
#     print(removeDuplicates(arr))
# main()























