# Rectangle class for the "Custom Classes in Python" task


class Rectangle:
    def __init__(self, length: int, width: int):
        if not isinstance(length, int) or not isinstance(width, int):
            raise TypeError("length and width must be integers")
        self.length = length
        self.width = width

    def __iter__(self):
        # length first, then width
        yield {"length": self.length}
        yield {"width": self.width}

    def __repr__(self):
        return f"Rectangle(length={self.length}, width={self.width})"


if __name__ == "__main__":
    rect = Rectangle(10, 5)
    for item in rect:
        print(item)
