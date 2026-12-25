"""
5) შექმენით ფუნქცია count_greater(nums, limit), რომელსაც გადაეცემა რიცხვების სია და ერთი დამატებითი რიცხვი. დაითვალეთ, რამდენი ელემენტია სიაში limit-ზე მეტი. გამოიყენეთ def, for და if
"""


def count_greater(nums,limit):
    count = 0
    for i in nums:
        if i > limit:
            count += 1
    print(count)


num = [3,1,2,6,4,5,9,7,8,0]
count_greater(num, 5)