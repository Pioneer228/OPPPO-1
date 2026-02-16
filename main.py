"""
Practice work 1.
Program processes a file with ADD, REM and PRINT commands
and manages a container of office equipment objects.

"""



from abc import ABC, abstractmethod

class OfficeEquipment(ABC): # pylint: disable=too-few-public-methods
    """Abstract base class for all office equipment objects."""

    def __init__(self, price: int, manufacturer: str):
        """Initialize common office equipment attributes."""

        self.price = price
        self.manufacturer = manufacturer

    @abstractmethod
    def info(self) -> str:
        """Return string representation of the equipment."""


class Mouse(OfficeEquipment): # pylint: disable=too-few-public-methods
    """Mouse device."""

    def __init__(self, price, manufacturer, mouse_type, buttons):
        """Initialize mouse parameters."""

        super().__init__(price, manufacturer)
        self.mouse_type = mouse_type
        self.buttons = buttons

    def info(self):
        return (f"Mouse | price={self.price}, manufacturer={self.manufacturer}, "
                f"type={self.mouse_type}, buttons={self.buttons}")


class Keyboard(OfficeEquipment): # pylint: disable=too-few-public-methods
    """Keyboard device."""

    def __init__(self, price, manufacturer, keyboard_type, connector):
        """Initialize keyboard parameters."""

        super().__init__(price, manufacturer)
        self.keyboard_type = keyboard_type
        self.connector = connector

    def info(self):
        return (f"Keyboard | price={self.price}, manufacturer={self.manufacturer}, "
                f"type={self.keyboard_type}, connector={self.connector}")


class Monitor(OfficeEquipment): # pylint: disable=too-few-public-methods
    """Monitor device."""

    def __init__(self, price, manufacturer, width, height):
        """Initialize monitor parameters."""

        super().__init__(price, manufacturer)
        self.width = width
        self.height = height

    def info(self):
        return (f"Monitor | price={self.price}, manufacturer={self.manufacturer}, "
                f"resolution={self.width}x{self.height}")


class Container:
    """Container for storing office equipment objects."""

    def __init__(self):
        """Create empty container."""

        self.items = []

    def add(self, item):
        """Add new item to the container."""

        self.items.append(item)

    def remove(self, condition):
        """Remove items that satisfy given condition."""

        self.items = [item for item in self.items if not condition(item)]

    def print_all(self):
        """Print all items stored in the container."""

        if not self.items:
            print("Container is empty")
        for item in self.items:
            print(item.info())


def parse_condition(condition_str):
    """Parse condition string and return predicate function."""

    field, operator, value = condition_str.split()

    def condition(obj):
        attr = getattr(obj, field)

        if operator == ">":
            return attr > int(value)

        if operator == "<":
            return attr < int(value)

        if operator == "==":
            return str(attr) == value

        return False

    return condition


def parse_add(parts):
    """Parse ADD command and create equipment object."""

    obj_type = parts[1]
    data = {}

    for part in parts[2:]:
        key, value = part.split("=")
        data[key] = value

    if obj_type == "Mouse":
        return Mouse(
            price=int(data["price"]),
            manufacturer=data["manufacturer"],
            mouse_type=data["mouse_type"],
            buttons=int(data["buttons"])
        )

    if obj_type == "Keyboard":
        return Keyboard(
            price=int(data["price"]),
            manufacturer=data["manufacturer"],
            keyboard_type=data["keyboard_type"],
            connector=data["connector"]
        )

    if obj_type == "Monitor":
        return Monitor(
            price=int(data["price"]),
            manufacturer=data["manufacturer"],
            width=int(data["width"]),
            height=int(data["height"])
        )

    raise ValueError("Unknown equipment type")


def process_file(filename):
    """Read file and process ADD, REM and PRINT commands."""

    container = Container()

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split()

            if parts[0] == "ADD":
                item = parse_add(parts)
                container.add(item)

            elif parts[0] == "REM":
                condition = parse_condition(" ".join(parts[1:]))
                container.remove(condition)

            elif parts[0] == "PRINT":
                container.print_all()


if __name__ == "__main__":
    process_file("input.txt")
