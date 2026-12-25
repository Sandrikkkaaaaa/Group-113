"""
3) შექმენით ფუნქცია count_even(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა დაითვალოს, რამდენი ლუწი რიცხვია სიაში და დაბეჭდოს რაოდენობა. გამოიყენეთ def, for და if
"""

def count_even(nums):
    count = 0
    for i in nums:
        if i %  2 == 0:
            count += 1
    print(count)

nums = [1,2,3,4,5,6,7,8,9,10]
count_even(nums)