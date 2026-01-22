"""
382. Linked List Random Node
Medium
Given a singly linked list, return a random node's value from the linked list. Each node must have the same probability of being chosen.

Implement the Solution class:

Solution(ListNode head) Initializes the object with the head of the singly-linked list head.
int getRandom() Chooses a node randomly from the list and returns its value. All the nodes of the list should be equally likely to be chosen.
 

Example 1:


Input
["Solution", "getRandom", "getRandom", "getRandom", "getRandom", "getRandom"]
[[[1, 2, 3]], [], [], [], [], []]
Output
[null, 1, 3, 2, 2, 3]

Explanation
Solution solution = new Solution([1, 2, 3]);
solution.getRandom(); // return 1
solution.getRandom(); // return 3
solution.getRandom(); // return 2
solution.getRandom(); // return 2
solution.getRandom(); // return 3
// getRandom() should return either 1, 2, or 3 randomly. Each element should have equal probability of returning.
 

Constraints:

The number of nodes in the linked list will be in the range [1, 104].
-104 <= Node.val <= 104
At most 104 calls will be made to getRandom.
 

Follow up:

What if the linked list is extremely large and its length is unknown to you?
Could you solve this efficiently without using extra space?

"""
import random
from scipy.stats import chisquare

from typing import Optional, Counter


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class ReservoirSamplingSolution:
    
    def __init__(self, head: Optional[ListNode]):
        self.head = head
    
    def getRandom(self) -> int:
        """time O(N), space O(1). randint() is called N times per call, which is very slow."""
        current_node = self.head
        result: int = -105
        node_count = 0  # counts of visited nodes
        while current_node is not None:
            node_count += 1
            # choose this node's value with 1/node_count probability
            if random.randint(1, node_count) == 1:
                result = current_node.val
            current_node = current_node.next
            
        return result


class Solution:
    
    def __init__(self, head: Optional[ListNode]):
        self.values = []
        while head:
            self.values.append(head.val)
            head = head.next
    
    def getRandom(self) -> int:
        """time: O(1), space O(n), per class instantiation. Amortized over multiple calls. """
        return random.choice(self.values)



# Your Solution object will be instantiated and called as such:
# obj = Solution(head)
# param_1 = obj.getRandom()

def t1() -> None:
    head = ListNode(1, ListNode(2, ListNode(3)))
    obj = Solution(head)
    results = []
    NUM_TRIALS = 10000
    for _ in range(NUM_TRIALS):
        results.append(obj.getRandom())    
    
    results_counter = Counter(results)
    print(f"{results_counter}")
    
    
def run_trials(head: ListNode, number_trials: int = 1) -> Counter:
    obj = Solution(head)
    results = []
    for _ in range(number_trials):
        results.append(obj.getRandom())
    
    return Counter(results)    
 
def check_randomness(number_nodes:int, number_trials:int, results_counter: Counter) -> None:
    
    # Chi-Squared Test
    # We want to test if the observed distribution matches the expected uniform distribution.
    
    # Collect observed frequencies for all nodes. 
    # Note: Linked list values are 1 to number_nodes.
    observed_frequencies = [results_counter[i] for i in range(1, number_nodes + 1)]
    
    # scipy.stats.chisquare compares the observed distribution against a uniform distribution by default.
    chi2_stat, p_value = chisquare(observed_frequencies)
    
    print(f"  Chi-squared Statistic: {chi2_stat:.2f}, P-value: {p_value:.4f}")
    
    # Interpretation of P-value:
    # < 0.05: Significant deviation (Biased)
    # > 0.99: Suspiciously uniform (Too perfect)
    # 0.05 - 0.99: Consistent with random noise (Random)
    if p_value < 0.05:
        print("  Conclusion: The distribution differs significantly from uniform (Likely BIASED).")
    elif p_value > 0.99:
        print("  Conclusion: The distribution is suspiciously uniform (Too Perfect/Non-Random).")
    else:
        print("  Conclusion: The distribution does not differ significantly from uniform (Appears RANDOM).")


def display_node_values(linked_list:ListNode) -> None:
    # print contents
    current_node = linked_list
    while current_node != None:
        print(f"{current_node.val}, ", end='')
        current_node = current_node.next
    
    print()

def create_linked_list() -> ListNode:
    # create a linked list of 100 nodes
    NODE_COUNT = 100
    head = ListNode(1, None)
    current_node = head
    for i in range(2, NODE_COUNT + 1 ):
        next_node = ListNode(i, None)
        current_node.next = next_node
        current_node = next_node
    
    # display_node_values(head)
    return head

def main():
    head = create_linked_list()
    n = 100_000
    result_counter = run_trials(head, n)
    print(f"for {n} trials, number results = {len(result_counter)}: {result_counter}")
    check_randomness(100,n,result_counter)


if __name__ == '__main__':
    main()