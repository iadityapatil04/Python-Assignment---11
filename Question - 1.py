def chkPrime (No):
    if(No <= 1):
        return False

    for i in range (2, No):
        if(No % i == 0):
            return False
    return True
        
def main():
    Value = int(input("Enter number :"))

    Result = chkPrime(Value)
    if(Result == True):
        print("prime number")
    else:
        print("Not prime number") 

if __name__ == "__main__":
    main()