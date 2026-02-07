#  File: lang_tests.py
#  Copyright (c) 2025 Robert L. Ross
#  All rights reserved.
#  Open-source license to come.
#  Created by: Robert L. Ross
#

def typeConversion() -> None:
    # python doesn't auto type-convert operands of the + operator
    one = "1"
    three = one + str(2) # explicit conversion or else will raise an error
    print("three=", three)
    three2 = 2 + int(one) # explicit conversion required
    print("\n", one,three, three2)

def arrayRepitition() -> None:
    list1 = [ [1] * 3]
    list2 = list1 * 3
    print(f"{list1=}, {list2=}")
    list1[0][0] = 99
    print(f"{list2=}")
    
    list5 = [[1]] * 3
    print("List5:", list5)
    list5[0][0] = 99
    print(list5)
    
    list6 = [1]
    print("List6:", list6 + [2])

    
def main() -> None:
    arrayRepitition()
    typeConversion()
    
if __name__ == '__main__':
    main()