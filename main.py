from src.warehouse import (
    Aisle,
    Rack,
    AGVBot,
    PickOrder,
    DeadlockCollisionError
)


# Create warehouse aisle
aisle1 = Aisle("A1", 20)

# Create storage racks
rack1 = Rack("R1", "Electronics", 50)
rack2 = Rack("R2", "Books", 100)

aisle1.add_rack(rack1)
aisle1.add_rack(rack2)


# Create AGV robots
bot1 = AGVBot("AGV-01", 0, 0)
bot2 = AGVBot("AGV-02", 2, 2)


# Create a pick order
order1 = PickOrder(
    "ORD-101",
    "Electronics",
    5,
    "Packing Station"
)


# Display warehouse information
print("\n===== WAREHOUSE DIGITAL TWIN =====")
aisle1.display()

print("\n===== AGV ROBOTS =====")
print(bot1.bot_id, bot1.get_position())
print(bot2.bot_id, bot2.get_position())

print("\n===== PICK ORDER =====")
order1.display()


# Demonstrate collision exception
print("\n===== COLLISION TEST =====")

try:
    bot1.move(2, 2, occupied_positions={bot2.get_position()})
except DeadlockCollisionError as error:
    print("Collision detected:", error)
