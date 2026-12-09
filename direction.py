class Direction:


    def __init__(self, name):
        self.name = name

    def direction(self):
        if self.name == "up":
            return 0, 1
        elif self.name == "down":
            return 0, -1
        elif self.name == "left":
            return -1, 0
        elif self.name == "right":
            return 1, 0
        else:
            raise ValueError("Invalid direction name")
