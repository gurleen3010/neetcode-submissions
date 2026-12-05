class MyHashSet:

    def __init__(self):
        self.myList = []

    def add(self, key: int) -> None:
        for k in self.myList:
            if key == k:
                return

        self.myList.append(key)

    def remove(self, key: int) -> None:
        if len(self.myList) == 0:
            return

        for k in self.myList:
            if key == k:
                self.myList.remove(k)
                return

    def contains(self, key: int) -> bool:
        if len(self.myList) == 0:
            return False

        for k in self.myList:
            if key == k:
                return True

        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)