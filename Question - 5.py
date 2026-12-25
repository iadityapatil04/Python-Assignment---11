
def chkPalindrome(No):
    Original = No
    Rev = 0
    Digit = 0

    while (No > 0):
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No //10

    if(Original == Rev):
        return True
    else:
        return False


def main():
    Value = int(input("Enter the number :"))
    Result = chkPalindrome(Value)

    if(Result == True):
        print("Palindrome")
    else:
        print("not palindrome")

if __name__ == "__main__":
    main()