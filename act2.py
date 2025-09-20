def factors(number):
    print("Factors of the",(number),"are: ")
    for i in range(1,number+1):
        if number%i==0:
            print(i)
number=int(input("Enter a number: "))
factors(number)
