class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def append(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1

    def prepend(self, data):
        new_node = Node(data)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1

    def get_node(self, index):
        if index < 0 or index >= self.length:
            return None
        current = self.head
        for _ in range(index):
            current = current.next
        return current

    def insert_at(self, index, data):
        if index < 0 or index > self.length:
            raise IndexError("Index out of range")
        if index == 0:
            self.prepend(data)
        elif index == self.length:
            self.append(data)
        else:
            new_node = Node(data)
            prev = self.get_node(index - 1)
            new_node.next = prev.next
            prev.next = new_node
            self.length += 1

    def pop_first(self):
        if self.length == 0:
            return None
        removed = self.head
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            removed.next = None
        self.length -= 1
        return removed.data

    def pop_last(self):
        if self.length == 0:
            return None
        removed = self.tail
        if self.length == 1:
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current.next != self.tail:
                current = current.next
            current.next = None
            self.tail = current
        self.length -= 1
        return removed.data

    def remove_at(self, index):
        if index < 0 or index >= self.length:
            raise IndexError("Index out of range")
        if index == 0:
            return self.pop_first()
        if index == self.length - 1:
            return self.pop_last()
        prev = self.get_node(index - 1)
        removed = prev.next
        prev.next = removed.next
        removed.next = None
        self.length -= 1
        return removed.data

    def set_value(self, index, data):
        temp = self.get_node(index)
        if temp:
            temp.data = data
            return True
        return False

    def reverse(self):
        temp = self.head
        self.head = self.tail
        self.tail = temp
        after = temp.next
        before = None
        for _ in range(self.length):
            after = temp.next
            temp.next = before
            before = temp
            temp = after

    def clear(self):
        self.head = None
        self.tail = None
        self.length = 0

    def __str__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        return " -> ".join(values) + " -> None"

# تجربة سريعة
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.prepend(5)
ll.insert_at(2, 15)
print(ll)  # 5 -> 10 -> 15 -> 20 -> None
ll.pop_last()
print(ll)  # 5 -> 10 -> 15 -> None
ll.remove_at(1)
print(ll)  # 5 -> 15 -> None