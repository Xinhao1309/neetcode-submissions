class LRUCache:

    
    class Node:

        def __init__(self, key: int, value: int, prev: Node=None, next: Node=None):
            self.key = key
            self.value = value
            self.prev = prev
            self.next = next


    def __init__(self, capacity: int):
        self.capacity = capacity
        self.sentinel = self.Node(-1, 0)
        self.sentinel.next = self.sentinel
        self.sentinel.prev = self.sentinel
        self.cache = {}

    def get(self, key: int) -> int:
        # first we check if the element even exists in the LRUCache
        pointer = self.cache.get(key, 0)

        if pointer == 0:
            return -1
        
        value = pointer.value
        self.cut_out(pointer)
        self.to_front(pointer)
        return value

    def put(self, key: int, value: int) -> None:
        # first we check if it already exists
        pointer = self.cache.get(key, 0)

        # the key is not in our cache yet
        if pointer == 0:
            if len(self.cache) >= self.capacity:
                self.removeLast()
            new_pointer = self.Node(key, value)
            self.cache[key] = new_pointer
            self.to_front(new_pointer)
        # the key already exists
        else:
            pointer.value = value 
            self.cut_out(pointer)
            self.to_front(pointer)

    def removeLast(self):
        
        #remove from hashmap
        key_of_last = self.sentinel.prev.key
        self.cache.pop(key_of_last)
        
        new_last = self.sentinel.prev.prev
        new_last.next = self.sentinel
        self.sentinel.prev = new_last


    def cut_out(self, pointer):
        # we cut it out of its currect place
        tmp = pointer.prev
        tmp.next = pointer.next
        pointer.next.prev = tmp

    def to_front(self, pointer):
        # we put it into the first position of our linkedlist
        tmp = self.sentinel.next
        self.sentinel.next = pointer 
        tmp.prev = pointer

        pointer.next = tmp
        pointer.prev = self.sentinel




        


