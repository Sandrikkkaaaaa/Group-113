"""
8) შექმენით ფუნქცია get_average(nums), რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა გამოთვალოს ამ რიცხვების საშუალო არითმეტიკული და დაბეჭდოს შედეგი. გამოიყენეთ def, sum() და len()
"""

def get_avarage(nums):
    avarage = sum(nums) / len(nums)
    print(avarage)

num = [7,6,4,3,9,10,8,5]
get_avarage(num)