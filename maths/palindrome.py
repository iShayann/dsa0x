def rev(n):
    s=0
    while n:
        r=n%10
        s=s*10+r
        n//=10
    return s

def main():
    n=input("Enter the number:")
    n=abs(int(n))
    isPali=lambda x : x==rev(x)
    print(isPali(n))
main()