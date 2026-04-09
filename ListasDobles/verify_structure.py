"""
Verification script for circular doubly linked list structure.

This module provides comprehensive testing to verify the correct implementation
of the circular doubly linked list, including pointer validation and traversal tests.
"""

from models import CircularDoublyLinkedList, Node


class LinkedListVerifier:
    """
    Verifies the integrity of a circular doubly linked list structure.
    
    Performs comprehensive tests including:
    - Circular structure validation
    - Pointer consistency checks
    - Traversal verification
    - Data integrity validation
    """
    
    def __init__(self, linked_list: CircularDoublyLinkedList):
        """
        Initialize the verifier.
        
        Args:
            linked_list (CircularDoublyLinkedList): List to verify
        """
        self.linked_list = linked_list
        self.errors = []
        self.warnings = []
        self.passed_tests = []
    
    def verify_all(self) -> bool:
        """
        Run all verification tests.
        
        Returns:
            bool: True if all tests pass, False otherwise
        """
        print("\n" + "="*70)
        print("🔍 CIRCULAR DOUBLY LINKED LIST VERIFICATION")
        print("="*70)
        
        if self.linked_list.get_size() == 0:
            print("⚠️  List is empty - skipping verification")
            return True
        
        # Run all tests
        self._test_circular_structure()
        self._test_pointer_consistency()
        self._test_forward_traversal()
        self._test_backward_traversal()
        self._test_circular_traversal()
        self._test_data_integrity()
        
        # Report results
        self._print_results()
        
        return len(self.errors) == 0
    
    def _test_circular_structure(self):
        """Verify circular structure (head.prev = tail, tail.next = head)."""
        test_name = "Circular Structure"
        try:
            head = self.linked_list.get_head()
            
            # Traverse to find tail
            current = head
            for _ in range(self.linked_list.get_size() - 1):
                current = current.next
            tail = current
            
            # Verify circular links
            if head.prev is not tail:
                self.errors.append(
                    f"{test_name}: head.prev does not point to tail"
                )
            elif tail.next is not head:
                self.errors.append(
                    f"{test_name}: tail.next does not point to head"
                )
            else:
                self.passed_tests.append(test_name)
        except Exception as e:
            self.errors.append(f"{test_name}: {str(e)}")
    
    def _test_pointer_consistency(self):
        """Verify that every next pointer has a matching prev pointer."""
        test_name = "Pointer Consistency"
        try:
            current = self.linked_list.get_head()
            node_count = 0
            
            for _ in range(self.linked_list.get_size()):
                next_node = current.next
                
                # Verify that next_node.prev points back to current
                if next_node.prev is not current:
                    self.errors.append(
                        f"{test_name}: Node '{current.data['name']}' -> next has inconsistent prev"
                    )
                    return
                
                current = next_node
                node_count += 1
            
            self.passed_tests.append(test_name)
        except Exception as e:
            self.errors.append(f"{test_name}: {str(e)}")
    
    def _test_forward_traversal(self):
        """Verify forward traversal (next pointers)."""
        test_name = "Forward Traversal"
        try:
            current = self.linked_list.get_head()
            visited = set()
            node_names = []
            
            for _ in range(self.linked_list.get_size()):
                node_id = id(current)
                
                if node_id in visited:
                    self.errors.append(
                        f"{test_name}: Revisited node before completing traversal"
                    )
                    return
                
                visited.add(node_id)
                node_names.append(current.data['name'])
                current = current.next
            
            # Verify we're back at head
            if current is not self.linked_list.get_head():
                self.errors.append(
                    f"{test_name}: Forward traversal did not return to head"
                )
            else:
                self.passed_tests.append(test_name)
                print(f"  ✓ Forward path: {' → '.join(node_names)} → (head)")
        except Exception as e:
            self.errors.append(f"{test_name}: {str(e)}")
    
    def _test_backward_traversal(self):
        """Verify backward traversal (prev pointers)."""
        test_name = "Backward Traversal"
        try:
            # Start from head and go backward
            current = self.linked_list.get_head()
            visited = set()
            node_names = []
            
            for _ in range(self.linked_list.get_size()):
                node_id = id(current)
                
                if node_id in visited:
                    self.errors.append(
                        f"{test_name}: Revisited node before completing traversal"
                    )
                    return
                
                visited.add(node_id)
                node_names.append(current.data['name'])
                current = current.prev
            
            # Verify we're back at head
            if current is not self.linked_list.get_head():
                self.errors.append(
                    f"{test_name}: Backward traversal did not return to head"
                )
            else:
                self.passed_tests.append(test_name)
                print(f"  ✓ Backward path: {' ← '.join(node_names)} ← (head)")
        except Exception as e:
            self.errors.append(f"{test_name}: {str(e)}")
    
    def _test_circular_traversal(self):
        """Verify circular traversal maintains list integrity."""
        test_name = "Circular Traversal Integrity"
        try:
            head = self.linked_list.get_head()
            expected_size = self.linked_list.get_size()
            
            # Test full forward loops
            for loop_num in range(3):
                current = head
                count = 0
                for _ in range(expected_size + 1):
                    count += 1
                    current = current.next
                
                # After size+1 steps, we should be back at head.next
                if current is not head.next:
                    self.errors.append(
                        f"{test_name}: Loop {loop_num + 1} - circular structure broken"
                    )
                    return
            
            self.passed_tests.append(test_name)
            print(f"  ✓ Verified 3 complete circular traversals without corruption")
        except Exception as e:
            self.errors.append(f"{test_name}: {str(e)}")
    
    def _test_data_integrity(self):
        """Verify all node data is intact."""
        test_name = "Data Integrity"
        try:
            current = self.linked_list.get_head()
            
            for _ in range(self.linked_list.get_size()):
                # Check required fields
                required_keys = {'id', 'name', 'type', 'image_path', 'stats'}
                if not all(key in current.data for key in required_keys):
                    missing = required_keys - set(current.data.keys())
                    self.errors.append(
                        f"{test_name}: Node missing fields: {missing}"
                    )
                    return
                
                # Verify stats structure
                if 'stats' in current.data:
                    stats = current.data['stats']
                    required_stats = {'hp', 'attack', 'defense', 'sp_atk', 'sp_def', 'speed'}
                    if not all(key in stats for key in required_stats):
                        self.warnings.append(
                            f"Node '{current.data['name']}' has incomplete stats"
                        )
                
                current = current.next
            
            self.passed_tests.append(test_name)
        except Exception as e:
            self.errors.append(f"{test_name}: {str(e)}")
    
    def _print_results(self):
        """Print verification results."""
        print("\n" + "-"*70)
        print("TEST RESULTS")
        print("-"*70)
        
        # Passed tests
        if self.passed_tests:
            print(f"\n✅ PASSED ({len(self.passed_tests)}):")
            for test in self.passed_tests:
                print(f"   ✓ {test}")
        
        # Warnings
        if self.warnings:
            print(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"   ⚠ {warning}")
        
        # Errors
        if self.errors:
            print(f"\n❌ ERRORS ({len(self.errors)}):")
            for error in self.errors:
                print(f"   ✗ {error}")
        
        # Summary
        print("\n" + "-"*70)
        if not self.errors:
            print("✅ ALL TESTS PASSED - STRUCTURE IS VALID")
            print(f"   Nodes: {self.linked_list.get_size()}")
            print(f"   Structure: Circular Doubly Linked List")
            print(f"   Head: {self.linked_list.get_head().data['name']}")
        else:
            print(f"❌ {len(self.errors)} TEST(S) FAILED")
        
        print("="*70 + "\n")


def verify_linked_list(pokemon_list: CircularDoublyLinkedList) -> bool:
    """
    Main verification function.
    
    Args:
        pokemon_list (CircularDoublyLinkedList): List to verify
    
    Returns:
        bool: True if list is valid, False otherwise
    """
    verifier = LinkedListVerifier(pokemon_list)
    return verifier.verify_all()


if __name__ == "__main__":
    # Example usage
    from main import PokemonDataManager
    
    print("🧪 Testing Circular Doubly Linked List Implementation\n")
    
    # Create list
    manager = PokemonDataManager()
    pokemon_list = manager.prepare_pokemon_list()
    
    # Verify
    is_valid = verify_linked_list(pokemon_list)
    
    # Exit with appropriate code
    exit(0 if is_valid else 1)
