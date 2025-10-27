class Contact:
    '''
    Contact class to represent a contact with a name and number.
    Attributes:
        name (str): The name of the contact.
        number (str): The phone number of the contact.
    '''
    def __init__(self, name: str, number: str):
        self.name = name
        self.number = number

    def __str__(self) -> str:
        return f"{self.name}: {self.number}"


class Node:
    '''
    Node class to represent a single entry in the hash table.
    Attributes:
        key (str): The key (name) of the contact.
        value (Contact): The value (Contact object) associated with the key.
        next (Node): Pointer to the next node in case of a collision.
    '''
    def __init__(self, key: str, value: Contact):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    '''
    HashTable class to represent a hash table for storing contacts.
    Attributes:
        size (int): The size of the hash table.
        data (list): The underlying array to store linked lists for collision handling.
    Methods:
        hash_function(key): Converts a string key into an array index.
        insert(key, value): Inserts a new contact into the hash table.
        search(key): Searches for a contact by name.
        print_table(): Prints the structure of the hash table.
    '''
    def __init__(self, size: int):
        self.size = size
        self.data = [None] * size

    def hash_function(self, key: str) -> int:
        # Simple hash using ASCII values summed and modulo table size
        return sum(ord(char) for char in key) % self.size

    def insert(self, key: str, number: str):
        index = self.hash_function(key)
        new_contact = Contact(key, number)
        new_node = Node(key, new_contact)

        # If no node exists at this index, insert directly
        if self.data[index] is None:
            self.data[index] = new_node
            return

        # Collision handling using linked list chaining
        current = self.data[index]
        while current:
            if current.key == key:
                # If contact already exists, update number
                current.value.number = number
                return
            if current.next is None:
                break
            current = current.next

        # Append new node to the chain
        current.next = new_node

    def search(self, key: str):
        index = self.hash_function(key)
        current = self.data[index]
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def print_table(self):
        for i in range(self.size):
            print(f"Index {i}:", end=" ")
            if self.data[i] is None:
                print("Empty")
            else:
                current = self.data[i]
                while current:
                    print(f"- {current.value}", end=" ")
                    current = current.next
                print()  # new line for next index


# -----------------------------
# TESTING THE HASH TABLE BELOW
# -----------------------------

if __name__ == "__main__":
    table = HashTable(10)
    table.print_table()

    print("\nInserting contacts...")
    table.insert("John", "909-876-1234")
    table.insert("Rebecca", "111-555-0002")
    table.print_table()

    print("\nSearching for 'John':")
    contact = table.search("John")
    print("Search result:", contact)

    print("\nTesting collisions and duplicates...")
    table.insert("Amy", "111-222-3333")
    table.insert("May", "222-333-1111")  # May collide with Amy
    table.print_table()

    print("\nUpdating existing contact...")
    table.insert("Rebecca", "999-444-9999")
    table.print_table()

    print("\nSearching for 'Chris' (not found):")
    print(table.search("Chris"))


# -----------------------------
# DESIGN MEMO
# -----------------------------
'''
Design Memo:

A hash table is an ideal structure for fast lookups because it uses a hash function
to map keys (like contact names) directly to indexes in an array. This allows
search, insertion, and update operations to run in O(1) time on average, which is
much faster than linear search through a list.

Collisions occur when two different keys map to the same index. In this
implementation, collisions are handled using separate chaining — meaning that each
array index holds the head of a linked list of nodes. When a collision happens, the
new contact is simply added to the end of that list. If the same key is inserted
again, the existing contact is updated instead of duplicated.

An engineer might choose a hash table over a list when they need to look up or
update data frequently and quickly. While lists are simple and efficient for
sequential access, searching them takes O(n) time. Trees, on the other hand, can
offer O(log n) time complexity and maintain sorted order, but are more complex to
implement. For large datasets with unique keys and frequent lookups, hash tables
offer the best performance and simplicity.
'''
