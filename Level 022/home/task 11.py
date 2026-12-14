"""
11) შექმენით სიტყვების სია, შემდეგ მის შემობრუნებულ ვერსიას გადაუარეთ for ციკლით, დაბეჭდეთ ყოველი მეორე ელემენტი (რომ გაიგოთ ყოველი მეორე აიღეთ ცვლადი რომელიც თავიდან 0 იქნება, ყოველ გამეორებაზე კი გაზრდით ერთით და შეამოწმეთ ლუწია თუ კენტი)
"""

words = ["alpha", "beta", "gamma", "delta", "epsilon"]
reversed_words = words[::-1]

count = 0

for word in reversed_words:
    if count % 2 == 0:
        print(word)
    count += 1

if count % 2 == 0:
    print("Count is Even")
else:
    print("Count is Odd")