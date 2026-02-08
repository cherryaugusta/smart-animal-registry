from src.core.base import Animal


class Cat(Animal):
    """
    Cat implementation.
    """
    def species(self) -> str:
        return "Cat"

    def make_sound(self) -> str:
        return "Meow"
