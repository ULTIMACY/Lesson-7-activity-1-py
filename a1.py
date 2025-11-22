fruits = ["Mango", "Banana", "Cherry", "Strawberry", "Grapes"]

print("The length of the fruits is: ", len(fruits))
print("The second fruit is: ", fruits[1])
print("The fourth fruit is: ", fruits[-2])

fruits.append("Pineapple")
print(fruits)

fruits.remove("Cherry")
print(fruits)

fruits.sort()
print(fruits)

fruits.pop(1)
print(fruits)

fruits.reverse()
print(fruits)


print("The multiplication of the fruits are: ", fruits * 2)

sliced = fruits[1:2]
print(sliced)

sliced.clear()
print(sliced)
