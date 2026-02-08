from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Animal(ABC):
    """
    Abstract base class defining the contract for all animals.
    """
    name: str
    age: int
    color: str

    @abstractmethod
    def species(self) -> str:
        """
        Returns the species name.
        """
        pass

    @abstractmethod
    def make_sound(self) -> str:
        """
        Returns the sound produced by the animal.
        """
        pass

    def profile(self) -> str:
        """
        Returns a standardized profile string.
        """
        return (
            f"Name: {self.name}, "
            f"Species: {self.species()}, "
            f"Age: {self.age}, "
            f"Color: {self.color}"
        )
