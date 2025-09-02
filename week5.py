from abc import ABC, abstractmethod
from typing import List

class Movable(ABC):
    """Abstract base class for anything that can move"""
    
    def __init__(self, name: str, speed: float):
        self._name = name
        self._speed = speed
    
    @abstractmethod
    def move(self) -> str:
        """Return a string describing how this object moves"""
        pass
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def speed(self) -> float:
        return self._speed
    
    def __str__(self) -> str:
        return f"{self._name} (speed: {self._speed} units)"

# ===== VEHICLE CLASSES =====
class Car(Movable):
    def __init__(self, name: str, speed: float, fuel_type: str):
        super().__init__(name, speed)
        self._fuel_type = fuel_type
    
    def move(self) -> str:
        return f"🚗 {self._name} is driving on the road at {self._speed} km/h"
    
    def honk(self) -> str:
        return "🔊 Beep beep!"

class Airplane(Movable):
    def __init__(self, name: str, speed: float, altitude: float):
        super().__init__(name, speed)
        self._altitude = altitude
    
    def move(self) -> str:
        return f"✈️ {self._name} is flying at {self._altitude} meters altitude"
    
    def take_off(self) -> str:
        return "🛫 Preparing for takeoff!"

class Boat(Movable):
    def __init__(self, name: str, speed: float, water_type: str):
        super().__init__(name, speed)
        self._water_type = water_type
    
    def move(self) -> str:
        return f"⛵ {self._name} is sailing on {self._water_type} water"
    
    def anchor(self) -> str:
        return "⚓ Dropping anchor!"

class Bicycle(Movable):
    def __init__(self, name: str, speed: float, gears: int):
        super().__init__(name, speed)
        self._gears = gears
    
    def move(self) -> str:
        return f"🚴 {self._name} is pedaling on gear {self._gears}"
    
    def ring_bell(self) -> str:
        return "🔔 Ring ring!"

# ===== ANIMAL CLASSES =====
class Bird(Movable):
    def __init__(self, name: str, speed: float, wingspan: float):
        super().__init__(name, speed)
        self._wingspan = wingspan
    
    def move(self) -> str:
        return f"🐦 {self._name} is flying with {self._wingspan}cm wingspan"
    
    def chirp(self) -> str:
        return "🎵 Chirp chirp!"

class Fish(Movable):
    def __init__(self, name: str, speed: float, depth: float):
        super().__init__(name, speed)
        self._depth = depth
    
    def move(self) -> str:
        return f"🐟 {self._name} is swimming at {self._depth} meters depth"
    
    def bubble(self) -> str:
        return "💦 Blub blub bubbles!"

class Snake(Movable):
    def __init__(self, name: str, speed: float, length: float):
        super().__init__(name, speed)
        self._length = length
    
    def move(self) -> str:
        return f"🐍 {self._name} is slithering through the grass"
    
    def hiss(self) -> str:
        return "🐍 Hssssss!"

class Kangaroo(Movable):
    def __init__(self, name: str, speed: float, jump_height: float):
        super().__init__(name, speed)
        self._jump_height = jump_height
    
    def move(self) -> str:
        return f"🦘 {self._name} is hopping {self._jump_height} meters high"
    
    def pouch_check(self) -> str:
        return "👶 Checking the pouch!"

class Cheetah(Movable):
    def __init__(self, name: str, speed: float, acceleration: float):
        super().__init__(name, speed)
        self._acceleration = acceleration
    
    def move(self) -> str:
        return f"🐆 {self._name} is running at {self._speed} km/h with rapid acceleration!"
    
    def hunt(self) -> str:
        return "🎯 On the hunt!"

# ===== MOVEMENT SIMULATOR =====
class MovementSimulator:
    """Simulates movement for various objects"""
    
    def __init__(self):
        self._movables = []
    
    def add_movable(self, movable: Movable) -> None:
        self._movables.append(movable)
    
    def simulate_movement(self) -> None:
        print("🏁 === MOVEMENT SIMULATION STARTED === 🏁")
        for movable in self._movables:
            print(movable.move())
        print()
    
    def show_all_objects(self) -> None:
        print("📋 === ALL OBJECTS IN SIMULATOR ===")
        for i, movable in enumerate(self._movables, 1):
            print(f"{i}. {movable}")
        print()
    
    def find_fastest(self) -> Movable:
        return max(self._movables, key=lambda x: x.speed)

# ===== DEMONSTRATION =====
def main():
    # Create simulator
    simulator = MovementSimulator()
    
    # Create vehicles
    sports_car = Car("Ferrari", 320, "Gasoline")
    boeing_plane = Airplane("Boeing 747", 900, 10000)
    sailboat = Boat("Sea Spirit", 25, "salt")
    mountain_bike = Bicycle("Trek", 30, 7)
    
    # Create animals
    eagle = Bird("Golden Eagle", 120, 220)
    shark = Fish("Great White Shark", 40, 200)
    python_snake = Snake("Python", 5, 3.5)
    joey = Kangaroo("Joey", 60, 2.5)
    cheetah = Cheetah("Lightning", 110, 9.0)
    
    # Add all objects to simulator
    simulator.add_movable(sports_car)
    simulator.add_movable(boeing_plane)
    simulator.add_movable(sailboat)
    simulator.add_movable(mountain_bike)
    simulator.add_movable(eagle)
    simulator.add_movable(shark)
    simulator.add_movable(python_snake)
    simulator.add_movable(joey)
    simulator.add_movable(cheetah)
    
    # Demonstrate the simulation
    simulator.show_all_objects()
    
    # Simulate movement (polymorphism in action!)
    print("🚀 === FIRST MOVEMENT SIMULATION ===")
    simulator.simulate_movement()
    
    # Show specialized actions
    print("🎭 === SPECIALIZED ACTIONS ===")
    print(sports_car.honk())
    print(boeing_plane.take_off())
    print(eagle.chirp())
    print(shark.bubble())
    print(cheetah.hunt())
    print()
    
    # Find the fastest object
    fastest = simulator.find_fastest()
    print(f"⚡ Fastest object: {fastest.name} at {fastest.speed} units")
    print(f"   How it moves: {fastest.move()}")
    print()
    
    # Demonstrate individual movements
    print("🎯 === INDIVIDUAL MOVEMENT DEMONSTRATION ===")
    movables = [sports_car, eagle, shark, python_snake, joey]
    
    for movable in movables:
        print(f"{movable.name}: {movable.move()}")
    
    # Show that we can treat all objects the same way
    print("\n🤖 === POLYMORPHISM DEMONSTRATION ===")
    print("All these objects have move() method, but behave differently:")
    
    mixed_list = [sports_car, eagle, sailboat, python_snake, mountain_bike]
    for obj in mixed_list:
        # We don't need to know what type it is - just call move()
        movement = obj.move()
        print(f"- {movement}")

if __name__ == "__main__":
    main()