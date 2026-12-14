"""
3) მომხმარებელს შემოატანინეთ რიცხვი 0-იდან 4-მდე და შეინახეთ ის "user_choice"-ის ცვლადში, შემდეგ ბოსტნეულსი სიიდან დაუბეჭდეთ ის ელემენტი რომელიც მომხმარებელმა აირჩია, ესეიგი იმ user_choice ინდექსზე მყოფი ელემენტი სიაში
"""

vegetables = ["Spinnach", "Lettuce", "Cucumber", "Tomato", "Carrot"]
user_choice = int(input("Enter a number between (0-4): "))
if user_choice == 0:
    print(vegetables[0])
elif user_choice == 1:
    print(vegetables[1])
elif user_choice == 2:
    print(vegetables[2])
elif user_choice == 3:
    print(vegetables[3])
elif user_choice == 4:
    print(vegetables[4])
else:
    print("Wrong input!")