def isPrime(n):
    if n<=1:
        return False
    if n<=3:
        return True
    if n%2==0 or n%3==0:
        return False
    for i in range(2,int(n**0.5)):
        if n%i==0:
            return False
    return True
def main():
    n=input("Enter the number:")
    n=abs(int(n))
    print(isPrime(n))
main()