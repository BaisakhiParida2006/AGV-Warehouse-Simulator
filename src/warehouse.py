class DeadlockCollisionError(Exception):
    """Custom exception for AGV collision or deadlock situations."""
    pass


class Aisle:
    def __init__(self, aisle_id, length):
        self.aisle_id = aisle_id
        self.length = length
        self.racks = []

    def add_rack(self, rack):
        self.racks.append(rack)

    def display(self):
        print(f"Aisle {self.aisle_id} | Length: {self.length}")
        for rack in self.racks:
            print(f"  - {rack}")


class Rack:
    def __init__(self, rack_id, product, quantity):
        self.rack_id = rack_id
        self.product = product
        self.quantity = quantity

    def __str__(self):
        return (
            f"Rack {self.rack_id}: "
            f"{self.product} (Quantity: {self.quantity})"
        )


class AGVBot:
    def __init__(self, bot_id, x=0, y=0):
        self.bot_id = bot_id
        self.x = x
        self.y = y
        self.status = "Idle"

    def move(self, new_x, new_y, occupied_positions=None):
        if occupied_positions is None:
            occupied_positions = set()

        if (new_x, new_y) in occupied_positions:
            raise DeadlockCollisionError(
                f"Position ({new_x}, {new_y}) is occupied!"
            )

        self.x = new_x
        self.y = new_y
        self.status = "Moving"

    def get_position(self):
        return (self.x, self.y)


class PickOrder:
    def __init__(self, order_id, product, quantity, destination):
        self.order_id = order_id
        self.product = product
        self.quantity = quantity
        self.destination = destination
        self.status = "Pending"

    def complete_order(self):
        self.status = "Completed"

    def display(self):
        print(
            f"Order {self.order_id}: {self.product} | "
            f"Quantity: {self.quantity} | Status: {self.status}"
        )
