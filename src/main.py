from src.animals.dog import Dog
from src.animals.cat import Cat
from src.animals.fish import Fish
from src.core.registry import AnimalRegistry


def main() -> None:
    registry = AnimalRegistry()

    registry.register(Dog(name="Rex", age=4, color="Black"))
    registry.register(Cat(name="Whiskers", age=2, color="White"))
    registry.register(Fish(name="Goldie", age=1, color="Gold"))

    for profile in registry.list_profiles():
        print(profile)

    for sound in registry.list_sounds():
        print(sound)


if __name__ == "__main__":
    main()
