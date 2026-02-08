from src.core.base import Animal
from src.core.traits import CanSwim


class Fish(Animal, CanSwim):
    """
    Fish implementation with swimming behavior.
    """
    def species(self) -> str:
        return "Fish"

    def make_sound(self) -> str:
        return "Blub"
