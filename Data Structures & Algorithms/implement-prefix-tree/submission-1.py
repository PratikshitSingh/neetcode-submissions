class Node:
    def __init__(self):
        self.children = [None]*26
        self.finish = False

class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        node = self.root
        
        for w in word:
            if node.children[ord(w)-ord('a')]:
                node = node.children[ord(w)-ord('a')]
            else:
                node.children[ord(w)-ord('a')] = Node()
                node = node.children[ord(w)-ord('a')]
        node.finish = True


    def search(self, word: str) -> bool:
        node = self.root

        for w in word:
            if node.children[ord(w)-ord('a')]:
                node = node.children[ord(w)-ord('a')]
            else:
                return False
        
        # node should not have any further children
        return node.finish
        

    def startsWith(self, prefix: str) -> bool:
        node = self.root

        for w in prefix:
            # print(w, node, vars(node))
            if node.children[ord(w)-ord('a')]:
                node = node.children[ord(w)-ord('a')]
            else:
                return False
        return True
        