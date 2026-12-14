class Node:
    def __init__(self):
        self.children = [None]*26
        self.end_of_word = False

class WordDictionary:
    def __init__(self):
        self.root = Node()
        

    def addWord(self, word: str) -> None:
        node = self.root

        for w in word:
            if node.children[ord(w)-ord('a')]:
                node = node.children[ord(w)-ord('a')]
            else:
                node.children[ord(w)-ord('a')] = Node()
                node = node.children[ord(w)-ord('a')]
        node.end_of_word = True


    def search(self, word: str) -> bool:
        
        def search_helper(idx, root):
            node = root
            
            for w in word[idx:]:
                # print(w, word)

                if w == ".":
                    for it_node in node.children:
                        if it_node and search_helper(idx+1, it_node):
                            return True
                    return False

                elif node.children[ord(w)-ord('a')]:
                    node = node.children[ord(w)-ord('a')]
                else:
                    return False
                idx += 1
            return node.end_of_word

        
        node = self.root
        return search_helper(0, node)
        
        