from src.core.base import Animal
from src.core.traits import CanGuard


class Dog(Animal, CanGuard):
    """
    Dog implementation with guarding behavior.
    """
    def species(self) -> str:
        return "Dog"

    def make_sound(self) -> str:
        return "Bark"
