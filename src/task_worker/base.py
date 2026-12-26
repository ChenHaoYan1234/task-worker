from abc import ABCMeta, abstractmethod
from .defines import Status, Error, Task
from typing import Any, Callable

# Abstract class for a task worker


class BaseTaskWorker(metaclass=ABCMeta):
    # Initialize the task worker
    @abstractmethod
    def __init__(self, name: str) -> None:
        pass

    # Put a task in the queue
    @abstractmethod
    def put(self, task: Task, args: tuple | None = None, kwargs: dict | None = None, callback: Callable[[Any], None] | None = None) -> None:
        pass

    # Get the status of the task worker
    @abstractmethod
    def status(self) -> Status:
        pass

    # Get the name of the task worker
    @abstractmethod
    def name(self) -> str:
        pass

    # Close the task worker
    @abstractmethod
    def close(self) -> None:
        pass

    @abstractmethod
    def getError(self) -> Error:
        pass
