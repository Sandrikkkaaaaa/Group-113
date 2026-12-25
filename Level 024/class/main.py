# def greetings():
#     print("Welcome to my program")
#     print("Have a nice day")

# print("Hi")

# greetings()


"""
1) შექმენით ფუქნცია welcome რომელიც დაბეჭდავს Welcome-ს და მის ქვემოთ Good Luck-ს. ფუნქცია გამოიძახეთ 2-ჯერ და დაწერეთ კომენტარით თქვენი აზრით რა არის ფუნქცია
"""

# def greeting():
#     print("Welcome")
#     print("Good Luck")

#ჩემი აზრით ფუნქცია არის შენი Custom დაწესებულება, გეგონება ახალ წესს ქმნი პითონში

# greeting()


"""
2) შექმენით ფუნქცია რომელიც მიიღებს 2 პარამეტრს: a და b და დაბეჭდავს მათ ნამრავლს. შემდეგ კი დაწერეთ ფუქნცია რომელიც მიიღებს სიას და დაბეჭდავს ამ სიის ყველა ელემენტის ჯამს
"""

# 1)

# def multiplication(a,b):
#     print(a * b)

# a = int(input("Num1: "))
# b = int(input("Num2: "))

# multiplication(a,b)


#  2)

# def add_elements(arr):
#     total = 0
#     for num in arr:
#         total += num
#     print(total)

# add_elements([1,2,3,4,5])


"""
შექმენით ხელით ფუნქცია manual_len რომელიც მიიღებს მასივი (სიას) arr პარამეტრად. თქვენი ამოცანაა დაბეჭდოთ ამ სიაში ელემენტების რაოდენობა
"""

# def manual_len(arr):
#     count = 0
#     for i in arr:
#         count += 1
#     print(count)
# manual_len(["Sandro", "Luka", "Gio", "Mate", "Nerse"])


def find_index(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            print(i)


find_index([5,1,2,7,3,8,9,3], 3)