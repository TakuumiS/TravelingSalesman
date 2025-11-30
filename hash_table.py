class HashTable:

    #Initialize the HashTable
    def __init__(self):
        self.size = 40
        self.map = [None] * self.size

    #Function to get the hash value. This returns the index of the key in the array.
    def _get_hash(self, key):
        return int(key) % self.size

    #Add a key-value pair to the hash table.
    def add(self, key, value):
        key_hash = self._get_hash(key)
        key_value = [key, value]

        if self.map[key_hash] is None:
            self.map[key_hash] = [key_value]
            return True
        else:
            for pair in self.map[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return False
            self.map[key_hash].append(key_value)
            return True

    #Retrieve the value associated with a key.
    def get(self, key):
        key_hash = self._get_hash(key)
        if self.map[key_hash] is None:
            return None
        else:
            for pair in self.map[key_hash]:
                if pair[0] == key:
                    return pair[1]
            return True

    def delete(self, key):
        key_hash = self._get_hash(key)
        if self.map[key_hash] is None:
            return None
        else:
            for i in range(len(self.map[key_hash])):
                if self.map[key_hash][i][0] == key:
                    self.map[key_hash].pop(i)
                    return True
            return True

