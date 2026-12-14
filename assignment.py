# Exercise 1
LinkedList = []
for i in range(6):
    LinkedList.append([-1, i + 1 if i < 5 else -1])

FirstNode = -1
FirstEmpty = 0


def IsEmpty():
    return FirstNode == -1


def IsFull():
    return FirstEmpty == -1


# Exercise 2
def Traverse():
    values = []
    current = FirstNode
    while current != -1:
        values.append(LinkedList[current][0])
        current = LinkedList[current][1]
    return values


# Exercise 3
def Search(Data):
    current = FirstNode
    while current != -1:
        if LinkedList[current][0] == Data:
            return current
        current = LinkedList[current][1]
    return -1


def CountNodes():
    count = 0
    current = FirstNode
    while current != -1:
        count += 1
        current = LinkedList[current][1]
    return count


# Exercise 4
def InsertFront(Data):
    global FirstNode, FirstEmpty
    if IsFull():
        return False

    new_index = FirstEmpty
    FirstEmpty = LinkedList[new_index][1]
    LinkedList[new_index] = [Data, FirstNode]
    FirstNode = new_index
    return True


# Exercise 5
def InsertEnd(Data):
    global FirstNode, FirstEmpty
    if IsFull():
        return False

    new_index = FirstEmpty
    FirstEmpty = LinkedList[new_index][1]
    LinkedList[new_index] = [Data, -1]

    if IsEmpty():
        FirstNode = new_index
    else:
        current = FirstNode
        while LinkedList[current][1] != -1:
            current = LinkedList[current][1]
        LinkedList[current][1] = new_index

    return True
