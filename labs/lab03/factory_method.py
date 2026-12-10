from abc import ABC, abstractmethod
from pathlib import Path

class Logger(ABC):
    @abstractmethod
    def log(self, message: str) -> None:
        pass

class ConsoleLogger(Logger):
    def log(self, message: str) -> None:
        print(message)

class FileLogger(Logger):
    def __init__(self, path: Path):
        self.path = path

    def log(self, message: str) -> None:
        with self.path.open("a", encoding="utf-8") as file:
            file.write(message + "\n")

class LoggerCreator(ABC):
    @abstractmethod
    def create_logger(self) -> Logger:
        pass

    def log_message(self, message: str) -> None:
        logger = self.create_logger()
        logger.log(message)

class ConsoleCreator(LoggerCreator):
    def create_logger(self) -> Logger:
        return ConsoleLogger()

class FileCreator(LoggerCreator):
    def __init__(self, path: Path):
        self.path = path

    def create_logger(self) -> Logger:
        return FileLogger(self.path)