def CountDigits(No):
    if (No == 0):
        return 1
    Count = 0
    while(No > 0):
        Count = Count + 1
        No = No  //10
    return Count
    
def main():
        Value = int(input("Enter Number :"))

        Ans = CountDigits(Value)
        print("Count of Digits is: ",Ans)

if __name__ == "__main__":
    main()