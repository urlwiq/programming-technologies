from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def paint(self) -> str:
        pass

class Checkbox(ABC):
    @abstractmethod
    def paint(self) -> str:
        pass

class WindowsButton(Button):
    def paint(self) -> str:
        return "Windows button"

class WindowsCheckbox(Checkbox):
    def paint(self) -> str:
        return "Windows checkbox"

class MacButton(Button):
    def paint(self) -> str:
        return "macOS button"

class MacCheckbox(Checkbox):
    def paint(self) -> str:
        return "macOS checkbox"

class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass

class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()

class Application:
    def __init__(self, factory: GUIFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def paint(self) -> tuple[str, str]:
        return self.button.paint(), self.checkbox.paint()