"""
6) შექმენით ფუნქცია count_occurrences(nums, target), რომელსაც გადაეცემა სია და საძიებელი რიცხვი. ფუნქციამ უნდა დაითვალოს, რამდენჯერ გვხვდება ეს რიცხვი სიაში. გამოიყენეთ def, for და if
"""

def count_occurrences(nums,target):
    count = 0
    for i in nums:
        if i == target:
            count += 1
    print(count)

num = [3,2,1,7,5,4,6,8,9,6,1,7,3,6,9,4,6]
count_occurrences(num,6)