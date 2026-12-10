from dataclasses import dataclass

@dataclass(frozen=True)
class Pizza:
    dough: str
    sauce: str
    toppings: tuple[str, ...]

class PizzaBuilder:
    def __init__(self, dough: str, sauce: str):
        self.dough = dough
        self.sauce = sauce
        self.toppings: list[str] = []

    def add(self, topping: str):
        self.toppings.append(topping)
        return self

    def build(self) -> Pizza:
        return Pizza(self.dough, self.sauce, tuple(self.toppings))

def make_hawaiian(builder: PizzaBuilder) -> Pizza:
    return builder.add("ham").add("pineapple").build()