from abc import ABC, abstractmethod

class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        pass

class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        pass

class GameObject(ABC):
    def __init__(self, id, name, x, y):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self):
        return self._id

    def getName(self):
        return self._name

    def getX(self):
        return self._x

    def getY(self):
        return self._y


class Unit(GameObject):
    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y)
        if hp < 0:
            raise ValueError("Здоровье не может быть отрицательным")
        self._hp = hp

    def isAlive(self):
        return self._hp > 0

    def getHp(self):
        return self._hp

    def receiveDamage(self, damage):
        if damage < 0:
            raise ValueError("Урон не может быть отрицательным")
        self._hp -= damage
        if self._hp < 0:
            self._hp = 0
        print(f"{self.getName()} получил {damage} урона. Осталось HP: {self._hp}")


class Building(GameObject):
    def __init__(self, id, name, x, y):
        super().__init__(id, name, x, y)
        self._is_built = False

    def isBuilt(self):
        return self._is_built
        
    def build(self):
        self._is_built = True
        print(f"{self.getName()} построен.")

class Archer(Unit, Attacker, Moveable):
    def attack(self, unit):
        if not self.isAlive():
            print(f"{self.getName()} мертв и не может атаковать.")
            return
        print(f"Лучник {self.getName()} атакует {unit.getName()}.")
        unit.receiveDamage(15)

    def move(self, x, y):
        self._x = x
        self._y = y
        print(f"Лучник {self.getName()} переместился на ({x}, {y}).")


class Fort(Building, Attacker):
    def attack(self, unit):
        if not self.isBuilt():
            print(f"Крепость {self.getName()} еще не построена.")
            return
        print(f"Крепость {self.getName()} стреляет по {unit.getName()}.")
        unit.receiveDamage(50)

class MobileHome(Building, Moveable):
    def move(self, x, y):
        if not self.isBuilt():
            print(f"Дом {self.getName()} еще не построен, ехать нельзя.")
            return
        self._x = x
        self._y = y
        print(f"Дом на колесах {self.getName()} переехал на ({x}, {y}).")

if __name__ == "__main__":
    print("--- Создание объектов ---")
    archer1 = Archer(1, "Робин", 0, 0, 100)
    archer2 = Archer(2, "Леголас", 10, 10, 100)
    fort1 = Fort(3, "Бастион", 5, 5)
    house1 = MobileHome(4, "Фургон", 2, 2)

    print("\n--- Проверка лучника ---")
    archer1.move(5, 5)
    archer1.attack(archer2)
    
    print("\n--- Проверка крепости ---")
    fort1.attack(archer2) # не построена
    fort1.build()
    fort1.attack(archer2) # построена

    print("\n--- Проверка дома на колесах ---")
    house1.move(20, 20) # не построен
    house1.build()
    house1.move(20, 20) # построен