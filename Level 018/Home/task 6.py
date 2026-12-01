"""
6) მომხმარებლებს შეაყვანინეთ ინდექსი და ახალი ფერი, შეცვალეთ ამ ინდექსზე არსებული ფერი სიაში colors = [თეთრი, შავი, ნარინჯისფერი, ვარდისფერი] და დაბეჭდეთ განახლებული სია
"""

colors = ["white", "black", "orange", "purple"]

index=int(input("Enter a index: "))
new_color=input("Enter a new color: ")

colors[index]=new_color

print(colors)