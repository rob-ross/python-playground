class TrieNode:
    def __init__(self, val:int, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

nodes = TrieNode(1, left=TrieNode(2, left=TrieNode(3), right=TrieNode(4)),
                 right=TrieNode(5, left=TrieNode(6), right=TrieNode(7)))

# Defined Binary Tree (TrieNode because it's intentionally a distinction with no "major" difference)
#               1
#     | --------|----------|
#     2                    5
# |---|---|            |---|---|
# 3       4            6       7
#

def bfs(cur):
    if cur == None:
        return
    print(cur.val)
    bfs(cur.left)
    bfs(cur.right)

def dfs(cur):
    if cur == None:
        return
    dfs(cur.left)
    dfs(cur.right)
    print(cur.val)

bfs(nodes)
print()
dfs(nodes)