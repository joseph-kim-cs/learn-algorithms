---
builds_on: tree-traversal, arrays-hashing
questions: mcq-trie-use, bigo-trie-insert, fc-trie, fill-trie, fill-trie-2, mcq-trie-search-cost, mcq-trie-end-flag, mcq-trie-vs-set, mcq-trie-wildcard, mcq-trie-shared
---
# Tries (Prefix Trees)

A tree where each edge is a character, so words with the same beginning share a path.

## The idea
To look up a word, walk down one letter at a time. The cost depends on the word's length, not on how many words are stored. A hash set can say whether a whole word exists, but only a trie can cheaply answer "does anything start with this?"

## Walkthrough
Storing `to`, `tea`, `ten`:
```text
root
 └─ t
    ├─ o *          (* marks the end of a word)
    └─ e
       ├─ a *
       └─ n *
prefix "te" exists; word "te" does not (no * there)
```

## Template
```python
class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["#"] = True                  # end-of-word marker

    def _walk(self, text):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and "#" in node

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

t = Trie()
for w in ["to", "tea", "ten"]:
    t.insert(w)
assert t.search("tea") and not t.search("te")
assert t.starts_with("te") and not t.starts_with("x")
```

## Cost
Insert and search are O(L) for a word of length `L`. Memory can be large: up to one node per character stored.

## Spot it when
- Autocomplete, spell checking, or searching a grid for many words at once.

## Watch out for
- Forgetting the end marker makes prefixes look like words.

## Connections
- [[tree-traversal]]: a trie is a tree with many children per node.
- [[backtracking]]: a trie prunes dead ends in word searches.
