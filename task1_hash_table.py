class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key):
        """Проста хеш-функція на базі built-in hash."""
        return hash(key) % self.size

    def insert(self, key, value):
        """Додає або оновлює пару (key, value) в хеш-таблиці."""
        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

    def get(self, key, default=None):
        """Повертає значення за ключем або default, якщо ключа немає."""
        index = self._hash(key)
        bucket = self.table[index]

        for k, v in bucket:
            if k == key:
                return v
        return default

    def delete(self, key):
        """
        Видаляє пару (key, value) з таблиці.
        Якщо ключ не знайдено — піднімає KeyError.
        """
        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return

        raise KeyError(f"Key '{key}' not found in HashTable")

    def __setitem__(self, key, value):
        self.insert(key, value)

    def __getitem__(self, key):
        value = self.get(key, default=None)
        if value is None and not any(k == key for k, _ in self.table[self._hash(key)]):
            raise KeyError(key)
        return value

    def __delitem__(self, key):
        self.delete(key)

    def __repr__(self):
        return f"HashTable({self.table})"


if __name__ == "__main__":
    ht = HashTable(size=5)
    ht.insert("apple", 10)
    ht.insert("banana", 20)
    ht.insert("orange", 30)

    print("Початкова таблиця:")
    print(ht)

    print("\nЗначення за ключем 'banana':", ht.get("banana"))

    print("\nВидаляємо 'banana'")
    ht.delete("banana")
    print("Після видалення:")
    print(ht)

    try:
        ht.delete("pear")
    except KeyError as e:
        print("\nОчікувана помилка при видаленні 'pear':", e)
