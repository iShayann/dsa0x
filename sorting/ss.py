
# def ssort(arr):
#     n=len(arr)
#     for i in range(0,n-1):
#         min=i
#         for j in range(i,n):
#             if arr[j]<arr[min]:
#                 min=j
#         arr[i],arr[min]=arr[min],arr[i]
# def main():
#     arr=[1,2,3,0]
#     ssort(arr)
#     print(arr)
# main()


def sort(arr):
    n=len(arr)
    for i in range(0,n-1):
        for j in range(0,n-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped=True
        if not swapped:
                break

def main():
    arr=[1,2,3,0]
    sort(arr)
    print(arr)
main()