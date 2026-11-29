class ListNode:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lnode = ListNode(0, 0)
        self.rnode = ListNode(0, 0)
        self.lnode.next = self.rnode
        self.rnode.prev = self.lnode
        self.lnode.prev = None
        self.rnode.next = None
        self.hashmap = {}

    def insert(self, node: ListNode):
        temp = self.rnode.prev
        temp.next = node
        self.rnode.prev = node
        node.prev = temp
        node.next = self.rnode

    def remove(self, node: ListNode):
        ln = node.prev
        rn = node.next
        ln.next = rn
        rn.prev = ln

    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1
        self.remove(self.hashmap[key])
        self.insert(self.hashmap[key])
        return self.hashmap[key].val

    def put(self, key: int, value: int) -> None:
        if key not in self.hashmap:
            node = ListNode(key, value)
            self.hashmap[key] = node
            self.insert(node)
        else:
            node = self.hashmap[key]
            self.remove(node)
            node.val = value
            self.insert(node)
            self.hashmap[key] = node
        if len(self.hashmap) > self.capacity:
            node = self.lnode.next
            del self.hashmap[node.key]
            self.remove(node)
            


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)