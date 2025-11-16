def locate_cards(cards,query):
    lo,hi=0,len(cards)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if cards[mid]==query:
            return mid
        elif cards[mid]<query:
            lo=mid+1
        else:
            hi=mid-1
    return -1
def main():
    cards=[1,2,3,4,5]
    query=0
    print(locate_cards(cards,query))
main()