
# def rots(arr,x):
#     lo,hi=0,len(arr)-1
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]==x:
#             return mid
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
#     arr=[5,6,1,2,3,4]
#     print(rots(arr,6))
# main()




# def bitonic_element(arr):
#     n=len(arr)
#     if n==1:return arr[0]
#     if arr[0]>arr[1]:return arr[0]
#     if arr[n-1]>arr[n-2]:return arr[n-1]
#     lo,hi=0,len(arr)
#     while lo<=hi:
#         mid=(lo+hi)//2
#         if arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]:
#             return arr[mid]
#         elif arr[mid]>arr[mid-1]:
#             lo=mid+1
#         else:
#             hi=mid-1
# def main():
#     arr=[1,2,3,4,3,2,1]
#     print(bitonic_element(arr))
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
#     arr=[1,2,2,2,3,4,4,5,5,6,6,7]
#     print(lb(arr,5))   #7
#     print(ub(arr,5)-1) #8
#     print(ub(arr,5)-lb(arr,5))
# main()