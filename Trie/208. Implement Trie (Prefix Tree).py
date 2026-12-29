class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        if not word:
            return

        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]

        current.is_end = True

    def search(self, word: str) -> bool:
        if not word or not self.root.children:
            return False

        current = self.root

        for char in word:
            if char not in current.children:
                return False
            current = current.children[char]

        return current.is_end

    def startsWith(self, prefix: str) -> bool:
        if not prefix or not self.root.children:
            return False

        current = self.root

        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
      
        return True

# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)