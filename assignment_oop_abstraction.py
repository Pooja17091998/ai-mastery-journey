from abc import ABC, abstractmethod
import math

# ==========================================
# EXERCISE 5: Abstraction
# ==========================================

# By inheriting from ABC, Shape becomes an abstract class. It CANNOT be instantiated directly.
class Shape(ABC):
    
    @abstractmethod
    def calculate_area(self) -> float:
        """Abstract method that all subclasses MUST implement"""
        pass

# Subclass 1: Circle
class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    # Implementing the mandated abstract method
    def calculate_area(self) -> float:
        return math.pi * (self.radius ** 2)

# Subclass 2: Rectangle
class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    # Implementing the mandated abstract method
    def calculate_area(self) -> float:
        return self.width * self.height


# --- Testing Abstraction ---
if __name__ == "__main__":
    # Attempting to run 'my_shape = Shape()' would throw a TypeError!
    
    circle = Circle(5)       # Radius = 5
    rect = Rectangle(4, 6)   # Width = 4, Height = 6
    
    print(f"Circle Area (Radius 5): {circle.calculate_area():.2f}")
    print(f"Rectangle Area (4x6): {rect.calculate_area():.2f}")