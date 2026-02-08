from typing import List
from src.core.base import Animal


class AnimalRegistry:
    """
    Central registry managing animal objects.
    """
    def __init__(self) -> None:
        self._animals: List[Animal] = []

    def register(self, animal: Animal) -> None:
        """
        Registers an animal.
        """
        self._animals.append(animal)

    def list_profiles(self) -> List[str]:
        """
        Returns all animal profiles.
        """
        return [animal.profile() for animal in self._animals]

    def list_sounds(self) -> List[str]:
        """
        Returns all animal sounds.
        """
        return [animal.make_sound() for animal in self._animals]
