"""
2) შექმენით სია სადაც ჩამოწერეთ 4 ბოსტნეულს, შემდეგ თქვენთვის ყველაზე 2 არასასურველი ამ სიიდან ჩაანცვლეთ ახალი ელემენტებით
"""

vegetables = ["Spinnach", "Lettuce", "Cucumber", "Tomato"]
print(vegetables)

user_vegetables = int(input("Select a vegetables index that you dont like: (0-3): "))
new_vegetable1 = input("Enter another vegetable: ")
vegetables[user_vegetables]=new_vegetable1

user_vegetables2 = int(input("Select another vegetables index that you dont like: (0-3): "))
new_vegetable2= input("Enter a second Vegetable: ")
vegetables[user_vegetables2]=new_vegetable2

print(vegetables)