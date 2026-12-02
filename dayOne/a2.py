content = ""
with open("in.txt", "r") as file:
    content = file.read()

myMap = dict()

for i in content.split("\n"):
    if myMap.get(i) is not None:
        myMap[i] += 1
    else:
        try:
            int(i)
            myMap[i] = 1
        except ValueError:
            continue

value = 1
count = 4
for num, key in sorted(myMap.items(), key=lambda item: item[1],  reverse=False):
    count -=1
    if count !=0:
        print(num)
        value *= int(num)
    else:
        break
print(value)
