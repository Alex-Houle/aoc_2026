import sys
from collections import Counter

if len(sys.argv) != 2:
    print("Need File Name")
    exit()

content = ""
with open(sys.argv[1], "r") as file:
    content = file.read()

myDict = dict()
myDict['r'] = 0
myDict['o'] = 1
myDict['y'] = 2
myDict['g'] = 3
myDict['b'] = 4
myDict['v'] = 5

myMap = Counter(content)
print(myMap)

content = 'r' * myMap['r'] + 'v' * myMap['v'] + 'b' * myMap['b'] + 'g' * myMap['g'] + 'y' * myMap['y'] + 'o' * myMap['o']

count = 0
last = 'r'
for i in content:
    if i == '\n': continue
    currNum = myDict[i]
    lastNum = myDict[last]

    move = 0
    if lastNum > currNum:
        move = 6 - abs(currNum - lastNum)
    elif lastNum < currNum:
        move = abs(currNum - lastNum)
    else:
        move = 6
    count += move
    last = i


print(count)
