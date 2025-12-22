from itertools import combinations

import math
import os
from pathlib import Path

PATH = os.path.dirname(__file__)
DATA_FILE_NAME = "data.txt"
TEST_FILE_NAME = "test_file.txt"

def load(file_name: str):
    
    data_file_path = Path(PATH, file_name)
    print(f"{data_file_path=}")
    
    points: list[tuple[int,int,int]] = []
    with open(data_file_path, mode='r', encoding="UTF-8") as input_file:
        for line in input_file:
            line = line.strip()
            x_str, y_str, z_str = line.split(',')
            point = (int(x_str), int(y_str), int(z_str))
            points.append(point)
    
    return points


class DisjointSetUnion:
    """
    An implementation of the Disjoint Set Union (DSU) or Union-Find data structure.
    
    This data structure is optimized with both path compression and union by size,
    making its operations nearly constant time on average.
    """
    
    def __init__(self, n: int):
        """
        Initializes the DSU with n elements, each in its own set.
        
        Args:
            n: The number of elements, indexed from 0 to n-1.
        """
        # parent[i] stores the parent of element i.
        # If parent[i] == i, then i is the root of its set.
        self._parent = list(range(n))
        # size[i] stores the size of the set rooted at i.
        # Only meaningful if i is a root.
        self._size = [1] * n
        self._num_sets = n

    @property
    def num_sets(self) -> int:
        """Returns the current number of disjoint sets."""
        return self._num_sets
    
    def find(self, i: int) -> int:
        """
        Finds the representative (root) of the set containing element i.
        
        This method uses path compression to flatten the tree structure,
        pointing nodes directly to the root for future lookups.
        
        Args:
            i: The element to find.
            
        Returns:
            The representative of the set.
        """
        if self._parent[i] == i:
            return i
        # Path compression: set the parent of i directly to the root.
        self._parent[i] = self.find(self._parent[i])
        return self._parent[i]
    
    def union(self, i: int, j: int) -> bool:
        """
        Merges the sets containing elements i and j.
        
        This method uses union by size: the smaller tree is always merged
        into the larger tree to keep the tree depth shallow.
        
        Args:
            i: The first element.
            j: The second element.
            
        Returns:
            True if the sets were merged, False if they were already in the same set.
        """
        root_i = self.find(i)
        root_j = self.find(j)
        
        if root_i != root_j:
            # Union by size: attach the smaller tree to the root of the larger tree.
            if self._size[root_i] < self._size[root_j]:
                root_i, root_j = root_j, root_i  # Ensure root_i is the larger set
            
            self._parent[root_j] = root_i
            self._size[root_i] += self._size[root_j]
            
            self._size[root_j] = 0  # added by RLR
            self._num_sets -= 1
            
            return True
        
        return False
    
    def to_sets(self) -> list[set]:
        """
        Groups all elements into a list of sets representing the disjoint sets.
        This is a helper method for viewing the final state and is not a
        core, highly-optimized DSU operation.
        
        Returns:
            A list of sets, where each set is a disjoint group of elements.
        """
        from collections import defaultdict
        sets = defaultdict(set)
        for i in range(len(self._parent)):
            root = self.find(i)
            sets[root].add(i)
        return list(sets.values())

def part1(data, count: int):
    connected = DisjointSetUnion(len(data))
    
    possible = list(combinations(range(len(data)), 2))
    possible.sort(key=lambda x: math.dist(data[x[0]], data[x[1]]))
    
    # print(possible)
    # print(connected._parent)
    # print(connected._size)
    # print("------------------")
    
    connection_count = 0
    for a, b in possible:
        connected.union(a, b)
        connection_count += 1
        
        # print(connected._parent)
        # print(connected._size)
        
        if connection_count == count:
            biggest = sorted(map(len, connected.to_sets()))[-3:]
            
            # print("------------------")        
            # print(connected._parent)
            # print(connected._size)
            # print("------------------")
            
            return math.prod(biggest)
        
def part2(data):
    connected = DisjointSetUnion(len(data))
    
    possible = list(combinations(range(len(data)), 2))
    possible.sort(key=lambda x: math.dist(data[x[0]], data[x[1]]))
    
    connection_count = 0
    for a, b in possible:
        if connected.union(a, b):
            connection_count += 1
            if connected.num_sets == 1:
                # print("------------------")
                # print(connected._parent)
                # print(connected._size)
                # print("------------------")
                return data[a][0] * data[b][0]
            
           
            

def main():
    # test data:
    test_data = load(TEST_FILE_NAME)
    product = part1(test_data, 10)
    print(f"TEST data: {product=}") # product = 40
    # -----------------------------
    # real data:
    data = load(DATA_FILE_NAME)
    product = part1(data, 1000)
    print(f"PROD data: {product=}") # PROD data: product=129564
    
    # part_two:
    print("Part Two")
    product = part2(test_data)
    print(f"TEST data: {product=}") # TEST data: product=25272
    product = part2(data)
    print(f"PROD data: {product=}") # PROD data: product=42047840

if __name__ == '__main__':
    main()
