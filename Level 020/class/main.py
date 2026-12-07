users = ["Luka", "Sandro", "Miriani", "Giorgi", "Anri"]
# index:   0        1          2          3       4

username=input("Username: ")

for index in range(5):
    if users[index] == username:
        print(index)

users = []

while True:
    option = input("no - to decline\nyes - everything else\nregister?: ")

    if option == "no":
        print("Something ekse")
    elif option == "0":
        break
    else:
        count += 1
        username = input("Enter your username: ")
        users.append(username)




"""
1) თქვენი ამოცანაა შექმნათ პროგრამა რომელიც მომხმარებლს მისცემს სახელის ჩაწერის საშვალებას სურვილის შემხვევაში და ასევე შეეძლება პროგრამის დახურვა რის დროსაც იბჭდება ყველა მის მიერ ჩაწერილი 
სახელი.


ალოგირთმი უნდა იყოს შემდგნაირი:
while - უყწვეტი პროგრამის დინება სანამ თქვენ არ გააჩერებთ
input - კითხეთ უნდა თუ არა სახელის ჩაწერა

შემდეგ პირობითი ბლოკით:

თუ სურს, მიიღეთ სახელი და ჩასვით სიაში
თუ არ სურს დაბეჭდეთ რომ სახელი არ დაემატა ამ ჯერად
თუ შეიტანა x გათიშეთ პროგრამა და ბოლოს არ დაგავიწყდეთ ყველა სახელის დაბეჭდვა
"""

name = ["sandro", "luka", "gio", "nika"]

while True:
    option = input("x - Close the program\ny - Everything Else\nn - Decline\n CASE SENSETIVE! \nWould You Like To Register?: ")
    if option == "x":
        break
    elif option == "y":
        username = input("Enter a name: ")
        name.append(username)
        print(f"Name {username}, is now in the list!")
    elif option == "n":
        print("Name didnt add!")
    else:
        print("Please Type Either 'x', 'y' or 'n'")
print(name)


"""
2) გაქვთ სია რომელშიც მოცემულია 40-იდან 50-მდე რიცხვები. თქვენ მოხმარებელს ეკითხებით საიძიებელ ელემენტს, ამოცანაა დაუბეჭდოთ სიაში საძიებელი ელემენტის ინდექსი. თუ ასეთ საერთოდ ვერ იპოვეთ მაშინ დაუბეჭდეთ -1
"""


numbers = [40,41,42,43,44,45,46,47,48,49,50]
target = int(input("Target: "))

found = True

for index in range(10):
    if numbers[index] == target:
        print(index)
        break
    if found == False:
        print(-1)