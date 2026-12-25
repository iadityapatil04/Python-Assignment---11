def ReverseNumber(No):
    Rev = 0
    Digit = 0

    while(No > 0):
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10
    return Rev

def main():
    Value = int(input("Enter Number :"))
    Ans = ReverseNumber(Value)
    print("Reverse Number is: ",Ans)

if __name__ == "__main__":
    main()