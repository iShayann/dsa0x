import math
def isPrime(n):
    if n<=1:return False
    if n<=3:return True
    if n%2==0 or n%3==0:return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
def main():
    n=input("Enter the no:")
    n=abs(int(float(n)))
    print(isPrime(n))
main()











# import math
# def count(n):
#     return 1 if n==0 else math.floor(math.log10(n))+1
# def main():
#     n=input("Enter the number:")
#     n=abs(float(int(n)))
#     print(count(n))
# main()


# def isPrime(n):
#     if n<=1:return False
#     if n<=3:return True
#     if n%2==0 or n%3==0: return False
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             return False
#     return True

# def main():
#     n=int(input("enter the no:"))
#     isP=lambda n:isPrime(n)
#     print(isP(n))
# main()





# def isPalindrome(n):
#     s,temp=0,n
#     while n:
#         r=n%10
#         s=(s*10)+r
#         n//=10
#     return s==temp

# def main():
#     n=int(input("Enter the no:"))
#     print(isPalindrome(n))
# main()





"""count"""
#n's 1 check 
#abs ing  the -ve resullts

# import math
# def count(n):
#     return 1 if n==0 else math.floor(math.log10(n)+1)

# def main():
#     n=input("Enter the number:")
#     n=abs(int(float(n)))
#     print(count(n))
# main()

"""factorial"""
#abs ing 
#writing the loop properly from 1 to n (in loops ie n+1)


# def fact(n):
#     f=1
#     for i in range(1,n+1):
#         f*=i
#     return f
# def main():
#     n=input("Enter the number:")
#     n=abs(int(float(n)))
#     print(fact(n))
# main()
"""gcd"""
#checking zero condition  also doing Euclidean approach

# def gcd(a,b):
#     # min=a if a<b else b
#     # if not(a  and b): return a or b 
#     # gcd=1
#     # for i in range(2,min+1):
#     #     if a%i==0 and b%i==0:
#     #         gcd=i
#     # return gcd
#     while b:
#         a,b=b,a%b
#     return a
# def main():
#     a=int(input("ENTER A:"))
#     b=int(input("ENTER B:"))
#     print(gcd(a,b))
# main()

"""isprime"""
#its less than sign also int()+1 

# def isPrime(n):
#     if n<=1:return False
#     if n<=3:return True
#     elif n%2==0 or n%3==0:return False
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             return False
#     return True
# def main():
#     a=int(input("Enter the number:"))
#     print(isPrime(a))
# main()

"""palindrome"""
#lambbda stored in variable and we pass value when callign it like isPali(n)
# def rev(n):
#     s=0
#     while n:
#         r=n%10
#         s=(s*10)+r
#         n//=10
#     return s
# def main():
#     n=int(input("Enter the number:"))
#     isPali=lambda x: x==rev(x)
#     print("x is",isPali(n))
# main()
