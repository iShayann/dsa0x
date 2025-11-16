def fact(n):
    f=1
    for i in range(1,n+1):
        f*=i
    return f
def main():
    n=input("Enter the number:")
    n=abs(int(n))
    print(fact(n))
main()