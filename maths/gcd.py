
#b,a%b
def gcd(a,b):
    # gcd=1
    # if not(a and b):
    #     return a or b
    # min=a if a<b else b
    # for i in range(1,min+1):
    #     if a%i==0 and b%i==0:
    #         gcd=i
    # return gcd
    while b:
        a,b=b,a%b
    return a
def main():
    a=int(input("A:"))
    b=int(input("B:"))
    print(gcd(a,b))
main()
    