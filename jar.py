class Jar:
    def __init__(self, capacity):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Invalid capacity")
        else:
            self.capacity = capacity
            self.cookies = 0
            
    def __str__(self):
        for i inr range self.cookies:
            print("🍪", end = "")

    def deposit(self, n):
        if not isinstance(n, int) or n <= 0:
            raise ValueError("Invalid deposit")
        if self.cookies + n > self.capacity:
            raise ValueError("Too much to deposit")
        else:
            self.cookies += n

    def withdraw(self, n):
        if not isinstance(n, int) or n <= 0:
            raise ValueError("Invalid withdraw")
        if self.cookies - n < 0:
            raise ValueError("Too much to withdraw")
        else:
            self.cookies -= n

    @property
    def capacity(self):
        if not isinstance(n, int) or n <= 0:
            raise ValueError("Invalid capacity")
        return self.capacity

    @property
    def size(self):
        return self.cookies
        