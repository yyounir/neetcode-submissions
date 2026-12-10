class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.currList = []

    def get(self, i: int) -> int:
        return self.currList[i]

    def set(self, i: int, n: int) -> None:
        self.currList[i] = n

    def pushback(self, n: int) -> None:
        if(len(self.currList) == self.capacity):
            self.resize()
            self.currList.append(n)
        else:
            self.currList.append(n)

    def popback(self) -> int:
        return self.currList.pop()

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return len(self.currList)
    
    def getCapacity(self) -> int:
        return self.capacity