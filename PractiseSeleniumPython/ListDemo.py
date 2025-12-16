values = [22, 55, 6.8, "Faizan", "ramsha", 300]

print(type(values))
print(values)
print(values[4])
print(values[-1])
values.insert(5,"Shayan")
print(values)
values.append(1234)
print(values)
values[4]="RAMSHA"
print(values)
print(values[-1])
print(values[3:6])
del values[0]
print(values)
values.reverse()
print(values)
print(values[5])
values.reverse()
print(values)

#Lists
fruits =["apple", "banana", "cherry", "date", "elderberry"]
print(fruits)
print("First fruit: "+fruits[0])
print("Last fruit: "+fruits[-1])
print("{}{}".format("Fruits from index 1 to 2: ",fruits[1:3]))

#tuples
person = ("Rahul", 25, 5.9)
print(person)
print("{}{}".format("Age : ",person[1]))

#Dictionary
car = {"make": "Toyota", "model": "Camry", "year": 2020, "color": "Blue"}
print(car)
print("Car model: "+car["model"])
car["Owner"]='Rahul'
print(car)
