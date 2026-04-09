"""
Data model classes for Circular Doubly Linked List implementation.

This module implements a Node class and CircularDoublyLinkedList class
following OOP principles with proper encapsulation and SRP.
"""


class Node:
    """
    Represents a single node in a circular doubly linked list.
    
    Attributes:
        data (dict): Contains the node's data with keys: id, name, type, image_path
        next (Node): Pointer to the next node in the list
        prev (Node): Pointer to the previous node in the list
    """
    
    def __init__(self, data):
        """
        Initialize a Node with the provided data.
        
        Args:
            data (dict): Dictionary containing node information with keys:
                        - id (int): Unique identifier
                        - name (str): Name of the Pokémon
                        - type (str): Type of the Pokémon
                        - image_path (str): Path to the Pokémon's image
        """
        self.data = data
        self.next = None
        self.prev = None
    
    def __repr__(self):
        """Return a string representation of the node."""
        return f"Node({self.data['name']})"


class CircularDoublyLinkedList:
    """
    Implementation of a circular doubly linked list (TDA - Abstract Data Type).
    
    Academic Requirements (according to course syllabus):
    - Implements abstract operations: insert, delete, search, traverse
    - Uses pointer-based navigation exclusively (no array indexing)
    - Maintains circular structure: head.prev → tail, tail.next → head
    - Manages memory efficiently through pointer reassignment
    
    In this structure:
    - Each node has both next and prev pointers
    - head.prev points to the tail (creating a circular structure)
    - tail.next points to the head (creating a circular structure)
    - All traversal must use pointer navigation, not array indexing
    
    Attributes:
        head (Node): Pointer to the first node in the list
        tail (Node): Pointer to the last node in the list
        size (int): Total number of nodes in the list
    """
    
    def __init__(self) -> None:
        """Initialize an empty circular doubly linked list."""
        self.head: Node = None
        self.tail: Node = None
        self.size: int = 0
    
    def is_empty(self) -> bool:
        """
        Check if the list is empty.
        
        Returns:
            bool: True if list contains no nodes, False otherwise
        """
        return self.size == 0
    
    def insert_at_end(self, data: dict) -> None:
        """
        Insert a new node with the given data at the end of the list (tail insertion).
        
        Time Complexity: O(1) - Constant time operation
        Space Complexity: O(1) - Only one new node created
        
        Args:
            data (dict): Dictionary containing node information with required keys
        
        Returns:
            None
        """
        new_node = Node(data)
        
        if self.head is None:
            # Insertion in empty list: initialize head and tail to same node
            self.head = new_node
            self.tail = new_node
            # Circular references: node points to itself
            new_node.next = new_node
            new_node.prev = new_node
        else:
            # Insertion at end: append after current tail
            # Step 1: Link new node to current tail
            new_node.prev = self.tail
            # Step 2: Link new node to head (maintain circular)
            new_node.next = self.head
            # Step 3: Update old tail's next pointer to new node
            self.tail.next = new_node
            # Step 4: Update head's prev pointer to new node (maintain circular)
            self.head.prev = new_node
            # Step 5: Update tail reference
            self.tail = new_node
        
        self.size += 1
    
    def insert_at_start(self, data: dict) -> None:
        """
        Insert a new node with the given data at the beginning of the list (head insertion).
        
        Time Complexity: O(1) - Constant time operation
        Space Complexity: O(1) - Only one new node created
        
        Args:
            data (dict): Dictionary containing node information with required keys
        
        Returns:
            None
        """
        new_node = Node(data)
        
        if self.head is None:
            # Insertion in empty list: initialize head and tail to same node
            self.head = new_node
            self.tail = new_node
            # Circular references: node points to itself
            new_node.next = new_node
            new_node.prev = new_node
        else:
            # Insertion at start: prepend before current head
            # Step 1: Link new node to current head
            new_node.next = self.head
            # Step 2: Link new node to tail (maintain circular)
            new_node.prev = self.tail
            # Step 3: Update head's prev pointer to new node
            self.head.prev = new_node
            # Step 4: Update tail's next pointer to new node (maintain circular)
            self.tail.next = new_node
            # Step 5: Update head reference
            self.head = new_node
        
        self.size += 1
    
    def insert_at_position(self, data: dict, position: int) -> None:
        """
        Insert a new node with the given data at a specific position (1-indexed).
        
        Time Complexity: O(n) - May require traversal to position
        Space Complexity: O(1) - Only one new node created
        
        Args:
            data (dict): Dictionary containing node information
            position (int): Position where to insert (1 = first position)
        
        Raises:
            ValueError: If position is invalid
        
        Returns:
            None
        """
        if position < 1 or position > self.size + 1:
            raise ValueError(f"Position must be between 1 and {self.size + 1}")
        
        if position == 1:
            self.insert_at_start(data)
        elif position == self.size + 1:
            self.insert_at_end(data)
        else:
            new_node = Node(data)
            # Traverse to position before insertion point
            current = self._get_node_at_position(position - 1)
            
            # Step 1: Link new node's next to current's next
            new_node.next = current.next
            # Step 2: Link new node's prev to current
            new_node.prev = current
            # Step 3: Update next node's prev pointer to new node
            current.next.prev = new_node
            # Step 4: Update current's next pointer to new node
            current.next = new_node
            
            self.size += 1
    
    def delete_by_value(self, pokemon_id: int) -> bool:
        """
        Search for and delete the first node with matching pokemon_id.
        
        Time Complexity: O(n) - May require full traversal
        Space Complexity: O(1) - In-place deletion
        
        Args:
            pokemon_id (int): The ID of the Pokémon to delete
        
        Returns:
            bool: True if deletion successful, False if not found
        
        Raises:
            ValueError: If list is empty
        """
        if self.size == 0:
            raise ValueError("Cannot delete from an empty list")
        
        # Search for node with matching pokemon_id
        node = self.search(pokemon_id)
        if node is None:
            return False
        
        # Handle single node deletion
        if self.size == 1:
            self.head = None
            self.tail = None
            self.size = 0
            return True
        
        # Handle deletion of head node
        if node is self.head:
            # Step 1: Move head pointer to next node
            self.head = self.head.next
            # Step 2: Update new head's prev pointer (circular)
            self.head.prev = self.tail
            # Step 3: Update tail's next pointer (circular)
            self.tail.next = self.head
        # Handle deletion of tail node
        elif node is self.tail:
            # Step 1: Move tail pointer to previous node
            self.tail = self.tail.prev
            # Step 2: Update new tail's next pointer (circular)
            self.tail.next = self.head
            # Step 3: Update head's prev pointer (circular)
            self.head.prev = self.tail
        # Handle deletion of middle node
        else:
            # Step 1: Link previous node to next node
            node.prev.next = node.next
            # Step 2: Link next node to previous node
            node.next.prev = node.prev
        
        self.size -= 1
        return True
    
    def delete_at_position(self, position: int) -> dict:
        """
        Delete the node at a specific position (1-indexed).
        
        Time Complexity: O(n) - May require traversal to position
        Space Complexity: O(1) - In-place deletion
        
        Args:
            position (int): Position of node to delete (1 = first position)
        
        Raises:
            ValueError: If position is invalid or list is empty
        
        Returns:
            dict: The data of the deleted node
        """
        if self.size == 0:
            raise ValueError("Cannot delete from an empty list")
        
        if position < 1 or position > self.size:
            raise ValueError(f"Position must be between 1 and {self.size}")
        
        if self.size == 1:
            # Only one node in the list
            data = self.head.data
            self.head = None
            self.tail = None
            self.size = 0
            return data
        
        if position == 1:
            data = self.head.data
            # Step 1: Move head pointer to next node
            self.head = self.head.next
            # Step 2: Update new head's prev pointer (circular)
            self.head.prev = self.tail
            # Step 3: Update tail's next pointer (circular)
            self.tail.next = self.head
        elif position == self.size:
            data = self.tail.data
            # Step 1: Move tail pointer to previous node
            self.tail = self.tail.prev
            # Step 2: Update new tail's next pointer (circular)
            self.tail.next = self.head
            # Step 3: Update head's prev pointer (circular)
            self.head.prev = self.tail
        else:
            node_to_delete = self._get_node_at_position(position)
            data = node_to_delete.data
            # Step 1: Link previous node to next node
            node_to_delete.prev.next = node_to_delete.next
            # Step 2: Link next node to previous node
            node_to_delete.next.prev = node_to_delete.prev
        
        self.size -= 1
        return data
    
    def search(self, pokemon_id: int) -> Node:
        """
        Search for a node with matching pokemon_id through pointer traversal.
        
        Time Complexity: O(n) - May require full traversal in worst case
        Space Complexity: O(1) - No additional data structures used
        
        Args:
            pokemon_id (int): The ID of the Pokémon to search for
        
        Returns:
            Node: The node containing the Pokémon with matching ID, or None if not found
        """
        if self.head is None:
            return None
        
        # Start traversal from head
        current = self.head
        
        # Traverse through entire list using pointer navigation
        for _ in range(self.size):
            if current.data.get('id') == pokemon_id:
                return current
            current = current.next
        
        # Not found
        return None
    
    def _get_node_at_position(self, position: int) -> Node:
        """
        Get the node at a specific position (1-indexed) through pointer traversal.
        
        Time Complexity: O(n) - Pointer traversal required
        Space Complexity: O(1) - No additional data structures used
        
        Args:
            position (int): Position of the node to retrieve (1-indexed)
        
        Returns:
            Node: The node at the specified position
        
        Raises:
            ValueError: If position is invalid
        """
        if position < 1 or position > self.size:
            raise ValueError(f"Position must be between 1 and {self.size}")
        
        if position <= self.size // 2:
            # Traverse from head (more efficient for positions near the beginning)
            current = self.head
            for _ in range(position - 1):
                current = current.next
        else:
            # Traverse from tail (more efficient for positions near the end)
            current = self.tail
            for _ in range(self.size - position):
                current = current.prev
        
        return current
    
    def get_data_at_position(self, position):
        """
        Retrieve data at a specific position (1-indexed).
        
        Args:
            position (int): Position of the data to retrieve
        
        Returns:
            dict: The data at the specified position
        
        Raises:
            ValueError: If position is invalid
        """
        node = self._get_node_at_position(position)
        return node.data
    
    def get_current_node(self, current_node):
        """
        Return the current node (used for navigation in the GUI).
        
        Args:
            current_node (Node): The current node
        
        Returns:
            Node: The current node passed as parameter
        """
        return current_node
    
    def get_next_node(self, current_node):
        """
        Navigate to the next node using pointer traversal.
        
        Args:
            current_node (Node): The current node
        
        Returns:
            Node: The next node in the circular list
        """
        if self.head is None:
            return None
        return current_node.next
    
    def get_previous_node(self, current_node):
        """
        Navigate to the previous node using pointer traversal.
        
        Args:
            current_node (Node): The current node
        
        Returns:
            Node: The previous node in the circular list
        """
        if self.head is None:
            return None
        return current_node.prev
    
    def get_position_of_node(self, target_node):
        """
        Find the position of a specific node through pointer traversal.
        
        Args:
            target_node (Node): The node to find
        
        Returns:
            int: The position of the node (1-indexed), or -1 if not found
        """
        if self.head is None:
            return -1
        
        current = self.head
        position = 1
        
        while True:
            if current is target_node:
                return position
            
            current = current.next
            position += 1
            
            # Stop if we've gone full circle without finding the node
            if current is self.head:
                return -1
    
    def display(self):
        """
        Display all nodes in the list through pointer traversal.
        
        Returns:
            str: A string representation of the entire list
        """
        if self.head is None:
            return "List is empty"
        
        result = []
        current = self.head
        
        for _ in range(self.size):
            result.append(f"{current.data['name']} (ID: {current.data['id']})")
            current = current.next
        
        return " <-> ".join(result)
    
    def get_size(self):
        """
        Get the total number of nodes in the list.
        
        Returns:
            int: The size of the list
        """
        return self.size
    
    def get_head(self):
        """
        Get the head node of the list.
        
        Returns:
            Node: The head node, or None if list is empty
        """
        return self.head
