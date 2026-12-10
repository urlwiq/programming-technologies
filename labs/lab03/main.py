from pathlib import Path
from tempfile import TemporaryDirectory

from singleton import Settings
from factory_method import ConsoleCreator, FileCreator
from abstract_factory import Application, MacFactory, WindowsFactory
from builder import PizzaBuilder, make_hawaiian

def run_tests():
    print("--- 1. Singleton ---")
    a = Settings("dark")
    b = Settings("light")
    print(f"a is b: {a is b}") 
    print(f"Тема у 'a': {a.theme}") 

    print("\n--- 2. Factory Method ---")
    ConsoleCreator().log_message("Application started")
    
    with TemporaryDirectory() as folder:
        path = Path(folder) / "app.log"
        FileCreator(path).log_message("Application started")
        print(f"Файл создан, текст внутри: {path.read_text(encoding='utf-8').strip()}")

    print("\n--- 3. Abstract Factory ---")
    app_mac = Application(MacFactory())
    print(f"Приложение для Mac: {app_mac.paint()}")
    
    app_win = Application(WindowsFactory())
    print(f"Приложение для Windows: {app_win.paint()}")

    print("\n--- 4. Builder ---")
    builder = PizzaBuilder("thin", "tomato")
    first = builder.add("cheese").build()
    second = builder.add("mushrooms").build()
    
    print(f"Первая пицца: {first.toppings}")
    print(f"Вторая пицца: {second.toppings}")
    print(f"Гавайская: {make_hawaiian(PizzaBuilder('thin', 'tomato')).toppings}")


if __name__ == "__main__":
    run_tests()