def SumDigits(No):
    Result = 0
    Digit = 0
    while (No > 0):
        Digit = No % 10
        Result = Result + Digit
        No = No //10
    return Result
def main():
    Value = int(input("Enter the number : "))

    Ans = SumDigits(Value)
    print("Sum of Digits is: ",Ans)

if __name__ == "__main__":
    main()