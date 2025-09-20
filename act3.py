def roman_integer(roman):

    roman_number={"M": 1000, "D": 500, "C": 100, "L": 50, "X": 10, "V": 5, "I": 1}
    result=0
    for i in range(0, len(roman)-1):
        if roman_number[roman[i]]<roman_number[roman[i+1]]:
            result-=roman_number[roman[i]]
        else:
            result+=roman_number[roman[i]]
    return result+roman_number[roman[-1]]

roman=input("Enter roman number: ")
print(roman_integer(roman))
            
