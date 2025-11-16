
"""linear search"""
# def peak_element(arr):
#     n=len(arr)
#     if n==1:return arr[0]
#     if arr[0]>arr[1]:return arr[0]
#     if arr[n-1]>arr[n-2]:return arr[n-1]
#     lo,hi=0,n-1
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if 0<mid<n-1:
#             if arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]:
#                 return arr[mid]
#             elif arr[mid]>arr[mid-1]:
#                 lo=mid+1
#             else:
#                 hi=mid-1

# def main():
#     arr=[1,2,3,5,2,1]
#     print(peak_element(arr))
# main()




def rotatesearch(arr,x):
    lo,hi=0,len(arr)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if arr[mid]==x:
            return mid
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
    arr=[5,1,2,3,4]
    print(rotatesearch(arr,5))
main()




















# def linear_search(arr,x):
#     position=0
#     while position<len(arr):
#         if arr[position]==x:
#             return position
#         position+=1
#     return -1
# def main():
#     arr=[1,2,0]
#     print(linear_search(arr,0))
# main()

"""binary search"""
# def bs(arr,x):
#     lo,hi=0,len(arr)-1
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]==x:
#             return mid
#         elif arr[mid]>x:
#             hi=mid-1
#         else:
#             lo=mid+1
#     return -1
# def main():
#     arr=[1,2,10,12,55,99]
#     print(bs(arr,55))
# main()

"""no of occurences"""

# def lb(arr,x):
#     lo,hi,ans=0,len(arr)-1,len(arr)
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>=x:
#             ans=mid
#             hi=mid-1
#         else:
#             lo=mid+1
#     return ans

# def ub(arr,x):
#     lo,hi,ans=0,len(arr)-1,len(arr)
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>x:
#             ans=mid
#             hi=mid-1
#         else:
#             lo=mid+1
#     return ans-1
# def main():
#     arr=[-1,-1,0,0,0,2,3,4]
#     x=0
#     fo=lb(arr,x)
#     lo=ub(arr,x)
#     print(lo-fo+1)
# main()



















# def lb(arr,x):
#     lo,hi,ans=0,len(arr)-1,len(arr)
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>=x:
#             ans=mid
#             hi=mid-1
#         else:
#             lo=mid+1
#     return ans
# def ub(arr,x):
#     lo,hi,ans=0,len(arr)-1,len(arr)
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>x:
#             ans=mid
#             hi=mid-1
#         else:
#             lo=mid+1
#     return ans
# def main():
#     arr=[0,1,4,6,7,8,8,8,9,9,10]
#     x=10
#     fo=lb(arr,x)
#     lo=ub(arr,x)-1
#     o=lo-fo+1
#     print(o)
# main()

"""peak element"""

# def peak_element(arr):
#     lo,hi,n=0,len(arr)-1,len(arr)
#     if n==1:return arr[0]
#     if arr[0]>arr[1]:return arr[0]
#     if arr[n-1]>arr[n-2]:return arr[n-1]
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]:
#             return arr[mid]
#         elif arr[mid]>arr[mid-1]:
#             lo=mid+1
#         else:
#             hi=mid-1

# def main():

#     arr=[1,2,3,5,3,2,1]
#     print(peak_element(arr))
# main()

# def peak_element(arr):
#     lo,hi=0,len(arr)-1
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]:
#             return arr[mid]
#         elif arr[mid]>arr[mid-1]:
#             lo=mid+1
#         else:
#             hi=mid-1
# def main():
#     arr=[1,2,3,4,5,4,3,2,1]
#     print(peak_element(arr))
# main()

"""rotated array search """

# def rots(arr,x):
#     lo,hi=0,len(arr)-1

#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]==x:
#             return mid
#         #checking if left part is sorted
#         if arr[lo]<=arr[mid]:
#             if arr[lo]<=x<=arr[mid]:
#                 hi=mid-1
#             else:
#                 lo=mid+1
#         else:
#             if arr[mid]<=x<=arr[hi]:
#                 lo=mid+1
#             else:
#                 hi=mid-1


# def main():
#     arr=[5,6,7,1,2,3,4]
#     print(rots(arr,3))
# main()




















# #searching in rotated array
# # def rots(arr,x):
#     lo,hi=0,len(arr)-1
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]==x:
#             return mid
        
#         #left half sorted
#         if arr[lo]<=arr[mid]:
#             if arr[lo]<=x<=arr[mid]:
#                 hi=mid-1
#             else:
#                 lo=mid+1
#         else:
#             if arr[mid]<=x<=arr[hi]:
#                 lo=mid+1
#             else:
#                 hi=mid-1

        

# def main():
#     arr=[7,8,9,1,2,3,5,6]
#     arr=[1,2,3,5,6,9,8,7]
#     x=5
#     print(rots(arr,x))
# main()




[5,1,3,4]



# def rots(arr,x):
#     lo,hi,n=0,len(arr)-1,len(arr)

#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]==x:
#             return mid
#         if arr[lo]<=arr[mid]:
#             if lo<=x<=mid:
#                 hi=mid-1
#             else:
#                 lo=mid+1
#         else:
#             if x<=mid<=hi:
#                 lo=mid+1
#             else:
#                 hi=mid-1    


# def main():
#     arr=[5,1,2,3,4]
#     print(rots(arr,5))
# main()

