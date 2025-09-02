🎯 Objective
Create a comprehensive book class hierarchy demonstrating inheritance, polymorphism, and encapsulation for different book genres and types.

📊 Class Hierarchy
Book (Abstract)
│
├── FictionBook
│   └── RomanceFiction (Jenny Han books)
│
└── NonFictionBook
    ├── MotivationalBook (Deep Work)
    ├── SelfDevelopmentBook (Robert Greene)
    ├── HistoricalBook
    ├── ChristianBook
    └── Article
📝 Key Features
-Abstract Base Class: `Book` with abstract method `get_description()`
- Encapsulation: Private attributes with property decorators
- Polymorphism: Each book type implements `get_description()` differently
-Inheritance: Specialized book types extend base functionality
- Library Management: Complete library system with borrowing/returning

📚 Book Types Implemented
1. Fiction Books (Jenny Han - Romance novels)
2.Motivational Books(Deep Work - Cal Newport)
3. Self Development Books(Robert Greene - Power dynamics)
4.Historical Books
5.Christian Books (C.S. Lewis - Mere Christianity)
6.Articles (Academic papers)
🛠️ Methods Included
- `borrow_book()` / `return_book()` - Library management
- `add_review()` - Rating system
- Specialized methods for each book type
- `get_description()` - Polymorphic behavior

---
 🚀 Movement Simulator
 🎯 Objective
Demonstrate polymorphism through different implementations of the `move()` method across various animals and vehicles.
📊 Class Hierarchy
```
Movable (Abstract)
│
├── VEHICLES
│   ├── Car
│   ├── Airplane
│   ├── Boat
│   └── Bicycle
│
└── ANIMALS
    ├── Bird
    ├── Fish
    ├── Snake
    ├── Kangaroo
    └── Cheetah
```

📝 Key Features
- Abstract Base Class: `Movable` with abstract method `move()`
-Polymorphism: Each⁰ class implements `move()` uniquely
-Multiple Categories: Both vehicles and animals
-Simulation System: `MovementSimulator` class to manage objects
-Specialized Actions: Unique methods for each class
 Animals Implemented
1.Bird - Flying with wingspan
2.Fish - Swimming at depth  
3.Snake - Slithering movement
4.Kangaroo - Hopping with jump height
5.Cheetah - Running with acceleration

🚗 Vehicles Implemented
1.Car - Driving on road
2. Airplane- Flying at altitude
3.Boat- Sailing on water
4.Bicycle - Pedaling with gears

🎮 Interactive Features
- Movement simulation for all objects
- Fastest object detection
- Individual movement demonstrations
- Specialized action methods