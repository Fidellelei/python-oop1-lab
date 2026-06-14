class Coffee:
    def __init__(self, size, price):
        # use property setter for validation
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        # ensure valid size
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = value

    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1