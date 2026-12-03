class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [None] * self.capacity
        self.size = 0


    def get(self, i: int) -> int:
        return self.arr[i]


    def set(self, i: int, n: int) -> None:
        self.arr[i] = n
        return


    def pushback(self, n: int) -> None:
        if self.getSize() == self.capacity:
            self.resize()
        self.arr[self.getSize()] = n
        self.size += 1
        return                


    def popback(self) -> int:
        num = self.arr[self.getSize() - 1]
        self.arr[self.getSize() - 1] = None
        self.size -= 1
        return num
 
    def resize(self) -> None:
        temp_arr = [None] * (self.capacity * 2) 
        for i in range(self.capacity):
            temp_arr[i] = self.arr[i]

        self.arr = temp_arr
        self.capacity *= 2
        return

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity
