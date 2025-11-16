"""
counting digits
"""
# import math
# def count(n):
#     # return 1 if n==0 else math.floor(math.log10(n))+1
#     ct=0
#     if n==0: return 1
#     while n:
#         r=n%10
#         ct+=1
#         n//=10
#     return ct 
# def main():
#     n=input("Enter the number:")
#     n=abs(int(float(n)))
#     print(count(n))
# main()

"""
gcd of two nos
"""
# def gcd(a,b):
#     # min=a if a<b else b
#     # if not(a and b):return a or b
#     # for i in range (1,min+1):
#     #     if a%i==0 and b%i==0:
#     #         gcd=i
#     # return gcd
#     while b:
#         a,b=b,a%b
#     return a
# def main():
#     a=int(input("Enter A:"))
#     b=int(input("Enter B:"))
#     print(gcd(a,b))
# main()


"""
Palindrome
"""
# def rev(n):
#     s=0
#     while n:
#         r=n%10
#         s=(s*10)+r
#         n//=10
#     return s
# def main():
#     n=input("enter the no:")
#     n=abs(int(float(n)))
#     isPali=lambda x:x==rev(x)
#     print(isPali(n))
# main()

"""
ISPRIME
"""
# def isPrime(n):
#     if n<=1: return False
#     if n<=3: return True
#     if n%2==0 or n%3==0: return False
#     for i in range(2,int(n**0.5)):
#         if n%i==0:
#             return False
#     return True
# def main():
#     n=input("Enter the number:")
#     n=abs(int(n))
#     print(isPrime(n))
# main()





"""
Factorial
"""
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