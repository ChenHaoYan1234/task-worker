from enum import Enum
from typing import Any, Callable, Dict, Tuple, TypedDict


class Task(TypedDict):
    '''
    Task to be executed.
    '''
    task: Callable
    args: Tuple | None
    kwargs: Dict[str, Any] | None
    callback: Callable[[Any], None] | None


class Error(Task):
    '''
    Task that raised an exception.
    '''
    error: Exception


class Status(Enum):
    '''
    Status of a worker.
    '''
    PENDING = 0
    FREE = 1
    CLOSED = 2
    UNAVAILABLE = 3
    ERROR = 4
