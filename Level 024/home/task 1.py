"""
2) შექმენით ფუნქცია print_range(start, end), რომელსაც გადაეცემა ორი რიცხვი. თუ მეორე რიცხვი პირველზე ნაკლებია, დაბეჭდეთ „არასწორი შუალედი“. სხვა შემთხვევაში დაბეჭდეთ ყველა რიცხვი მოცემულ შუალედში. გამოიყენეთ def, for და if
"""


def print_range(start, end):
    if end < start:
        print("არასწორი შუალედი!")
    else:
        for num in range(start, end + 1):
            print(num)


print_range(5,20)