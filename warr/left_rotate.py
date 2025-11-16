"""
left rotate an array by ONE place
[1,2,3,4,5]

[2,3,4,5,1]

# """
# def rotateleft(arr):
#     temp=arr[0]
#     n=len(arr)
#     for i in range(1,n):
#         arr[i-1]=arr[i]
#     arr[n-1]=temp

# def main():
#     arr=[1,2,3,4,5]
#     print(arr)
#     rotateleft(arr)
#     print(arr)
# main()




# def rotateleft(arr):
#     n=len(arr)
#     k=arr[0]
#     for i in range(1,n):
#         arr[i-1]=arr[i]
#     arr[n-1]=k
# def main():
#     arr=[1,2,3,4,5]
#     print(arr)
#     rotateleft(arr)
#     print(arr)

# main()

"""
left rotate an array by d places
d>len : d=d-len
    multiples -> d=d%len
[1,2,3,4,5]
d=2

[3,4,5,1,2]

# """
def reverse(arr):
    n=len(arr)
    for i in range(0,n//2):
        arr[n-1-i],arr[i]=arr[i],arr[n-1-i]
    return arr
def rev01(arr,d):
    temp=[]
    for i in range(0,d):
        temp.append(arr[i])
    reverse(temp)
    return temp
def rev02(arr,d):
    temp=[]
    n=len(arr)
    for i in range(d,n):
        temp.append(arr[i])
    reverse(temp)
    return  temp



def leftrotatebyd(arr,d):
    rot=rev01(arr,d)+rev02(arr,d)
    reverse(rot)
    return rot
    # n=len(arr)
    # temp=[]
    # for i in range(0,d):
    #     temp.append(arr[i])
    # for i in range(d,n):
    #     arr[i-d]=arr[i]
    # for i in range(n-d,n):
    #     arr[i]=temp[i-(n-d)]    



def main():
    d=int(input("Enter the number:"))
    arr=[1,2,3,4,5]
    print(arr)
    arr=leftrotatebyd(arr,d)
    print(arr)
main()





# def lr(arr,d):
#     n=len(arr)
#     temp,temp1=[],[]
#     #first d elements store
#     for i in range(0,d):
#         temp1.append(arr[i])
    
#     for i in range(0,n-d):
#         arr[n-i]=arr[i]
#         temp.append(arr[i-1])
#     temp=temp+temp1
#     return temp    



# def main():
#     arr=[1,2,3,4,5]
#     d=int(input("D:"))
#     # temp=[]
#     # for i in range(0,d):
#     #     temp.append(arr[i])
#     # temp.append(3)
#     # print(temp)
#     print(lr(arr,d))

# main()