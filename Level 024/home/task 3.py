"""
4) შექმენით ფუნქცია count_positive(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა დაითვალოს დადებითი რიცხვების რაოდენობა და დაბეჭდოს შედეგი. გამოიყენეთ def, for და if
"""

def count_positive(nums):
    count = 0
    for i in nums:
        if i > 0:
            count += 1
    print(f"Positive Numbers: {count}")


num = [3,7,1,-5,4,6,2,-8,9]

count_positive(num)