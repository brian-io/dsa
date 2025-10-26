class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class SinglyLinkedList:
    def __init__(self):
        self.tail = None
        self.head = None
        self.size = 0

    # def append(self, data):
    #     node = Node(data)
    #
    #     if self.tail is None:
    #         self.tail = node
    #     else:
    #         current = self.tail
    #         while current.next:
    #             current = current.next
    #         current.next = node

    # A faster append operation
    def append(self, data):
        node = Node(data)

        if self.head:
            self.tail.next = node
            self.tail = node        # append new nodes
        else:
            self.tail = node        # points to the first node in the list
            self.head = node

        self.size += 1

    def iter(self):
        current = self.tail

        while current:
            val = current.data
            current = current.next
            yield val

    def delete(self, data):
        current = self.tail
        prev = self.tail

        while current:
            if current.data == data:
                if current == self.tail:
                    self.tail = current.next
                else:
                    prev.next = current.next

                self.size -= 1
                return
            prev = current
            current = current.next

    # list search
    def search(self, data):
        for node in self.iter():
            if data == node:
                return True
        return False

    # Clearing the list
    def clear(self):
        self.tail = None
        self.head = None


# Append a few items
words = SinglyLinkedList()
words.append('egg')
words.append('ham')
words.append('spam')

# Traverse the link
# current = words.tail
# while current:
#     print(current.data)
#     current = current.next
for word in words.iter():
    print(word)