"""
7) შექმენით ფუნქცია find_largest(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა იპოვოს და დაბეჭდოს სიაში ყველაზე დიდი რიცხვი. არ გამოიყენოთ ჩაშენებული max() ფუნქცია. გამოიყენეთ def, for და if
"""

def find_largest(nums):
    largest = 0
    for i in nums:
        if i > largest:
            largest = i
    print(largest)

num = [3,4,1,2,7,6,8,9,10]
find_largest(num)