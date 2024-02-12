import enum
import multiprocessing
import typing


class Task(typing.TypedDict):
    task: typing.Callable
    args: typing.Tuple | None
    kwargs: typing.Dict[str, typing.Any] | None
    callback: typing.Callable[[typing.Any], None] | None

class Error(Task):
    error: Exception

MAX_WORKER = multiprocessing.cpu_count() - 1


class TypeWorker(enum.Enum):
    '''
    Type of worker.
    '''
    THREAD_TYPE = 0
    PROCESS_TYPE = 1


class Status(enum.Enum):
    '''
    Status of a worker.
    '''
    PENDING = 0
    FREE = 1
    CLOSED = 2
    UNAVAILABLE = 3
    ERROR = 4
