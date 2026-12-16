# # I am making this code with my hands no ai help


#  #Part 1 (basic print)

# print ('I am making this code with my hands no ai help')

# print ('I will not use any ai help to make this code')


#  #part 2 (variables)

#   #srting

# writer_name = 'shafin'
# print (f'The writer of this code is {writer_name} ')

# food = 'homemade food'
# print (f'{writer_name} usually eats {food}')

# store = "Super market"
# print (f"{writer_name} will buy some items from {store} to make his favourite {food}")

#   #integers

# age = 13 
# print (f"{writer_name}'s age is {age}")

# quantity = 3 
# print (f"{writer_name} will buy {quantity} eggs to make {food}.")

#   #float

# prize =  6.3 
# print (f"the prize of egg is {prize}$")
# curr_age = 13.4 
# print (f"{writer_name} is now {curr_age}")

#   #boolean

# ai_use = False 
# if ai_use:
#     print ("Why you used AI?")  
# else:
#     print ("Goodjob! You are doing great!")  

# hand_writen = True
# if hand_writen:
#     print ("Nice!")
# else: 
#     print ("Why?")  


#  #part 3 (typecasting)

# print (type(ai_use)) 

# prize = int(prize)
# print(f"But now the egg prize is {prize}")

# quantity = float(quantity)
# print(f"{writer_name} will spend {quantity} taka")

# age = str(age)
# age +='1'
# print(f"This is for testing that {age}")

# egg_sale = True
# if egg_sale:
#     prize = int(prize)
#     prize -= 1
#     print(f"Sale prize is {prize}$")
# else:
#     prize = int(prize)
#     prize += 1
#     print(f"Now the prize is {prize}$")

# name = "shafin" 

# name = bool(name)
# if name: 
#     print("Continue")
# else:
#     print("Please write your name")


# #part 4 (input)

# print("tell me your name.")
# name = input("ans: ")
# age = int(input("also age: "))

# user_age = age
# user_name = name
# user_age += 2.34


# print(f"hello {user_name}")
# print(f"{user_name} is {age} years old")
# print(f"But after 2.34 years later his age will be {user_age}")
#  #23:39


#  #part 5 (MATHEMETICS)

#   #part 5.1 (AREA CAL.)

# print("Now I will learn doing some math using python.")
# print("Firstly area of a squer")

# lenght = float(input("Write a lenght of your squer:  "))
# widht = float(input("Write a width of your squer:  "))

# area = lenght * widht

# print(f"So, the area is {area}cm²")

#   #part 5.2 (DAILY CAL.)
# story_mc = input("To continue our story please tell us your name:  ")
# item1 = input("Also what do u want to buy:  ")
# quantity1 = float(input(f"Also how many {item1} do u want to buy:  "))
# prize1 = float(input(f"What wil be the prize of a {item1}:  "))
# quantity1_1 = int(quantity1)
# total1 = quantity1 * prize1

# item2 = input("Now for your second item:  ")
# quantity2 = float(input(f"and how many {item2} do u want to buy:  "))
# prize2 = float(input(f"What wil be the prize of a {item2}:  "))
# total2 = quantity2 * prize2
# quantity2_2 = int(quantity2)

# total = total1 + total2

# print(f"Today, {story_mc} got some free time. In his free time he tought to have a list of his shopping. In the shopping he bought {quantity1_1} {item1}/s which cost {total1}$ and {quantity2_2} {item2}/s which cost him {total2}$ ")
# print(f"So, in shopping {story_mc} spend {total}$")

#     #part 5.3 (inport math)

# import math

# x = float(input("type a num so that python can make a squer root:  "))
# y = math.sqrt(x)
# print(f"So, the squer root of {x} is {round(y , 3)}.")

#     #part 5.4 (Circle)

# import math

# print("Today, we will learn that how to calculate the area of a circle. As we all know that the equation of the circle is πr².")
# print("Now imagine a circle")

# r = float(input("Now write the radius of your cicle:  "))

# area = math.pi * (r ** 2)

# print(f"So, after the calculation. Python says that the area of your imagined circle is {round(area , 3)}")

      #part 5.5 (a² + b² = c²)

# import math

# print("Do you know that according to pithagoras in a 90° tringle 'a² + b² = c²' ")
# print("so think about a 90° triangle")

# a = float(input("Now tell me that what is the size of a:  "))
# b = float(input("Now tell me that what is the size of b:  "))

# c = math.sqrt(pow(a, 2) + pow(b, 2))

# print(f"So, the side c is {round(c, 3)}cm")


   #part 6 (if) 

num = float(input("choose a number between 0-20:  "))
if num == 100:
 print("hello")
elif 0 <= num <=20:
 print('So, you choosed your number wisely!')
else:
 print("please choose a number betwen 0-20") 
