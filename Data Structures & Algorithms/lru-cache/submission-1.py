class ListNode:
    def __init__(self, key,val):
        self.key = key 
        self.val = val 
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.dic ={}
        self.head = ListNode(-1,-1)
        self.tail = ListNode(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        

    def get(self, key: int) -> int:
        if key not in self.dic:
            return -1
        
        cur_node = self.dic[key]
        self.remove(cur_node)
        self.add(cur_node)
        return cur_node.val

    def put(self, key: int, val: int) -> None:
        if key in self.dic:
            node_to_delete = self.dic[key]
            self.remove(node_to_delete)
        
        new_node = ListNode(key,val)
        self.dic[key]= new_node
        self.add(new_node)
        if len(self.dic)> self.capacity:
            node_to_del = self.head.next
            self.head.next = node_to_del.next
            node_to_del.next.prev = self.head
            del self.dic[node_to_del.key]

    
    def remove(self,node):
        prev = node.prev
        prev.next = node.next
        node.next.prev = prev

    def add(self, node):
        prev = self.tail.prev
        prev.next = node 
        node.next = self.tail
        self.tail.prev = node
        node.prev = prev
        
