from singleton import Singleton
from prototype import Car
from factory import Factory

def test_singleton():
    print("Singleton Test")
    obj1 = Singleton()
    obj2 = Singleton()
    print("Object 1 ID:", id(obj1))
    print("Object 2 ID:", id(obj2))
    print("Same instance?", obj1 is obj2)
    print()

def test_prototype():
    print("Prototype Test")
    car1 = Car("BMW", "Red")
    car2 = car1.clone()
    car2.color = "Blue"
    print("Original:", car1)
    print("Clone:", car2)
    print()

def test_factory():
    print("Factory Test")
    factory = Factory()
    productA = factory.create_product("A")
    productB = factory.create_product("B")
    print(productA.use())
    print(productB.use())
    print()

if __name__ == "__main__":
    test_singleton()
    test_prototype()
    test_factory()