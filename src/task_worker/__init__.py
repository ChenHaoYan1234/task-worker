from importlib.metadata import version

from . import cleanup as _cleanup
from .defines import Error, Status, Task
from .setting import Setting, getGlobalSetting, setGlobalSetting
from .taskWorker import WorkerThread, WorkerProcess
from .workerPool import WorkerPoolThread

try:
    __version__ = version("task-worker")
except:
    __version__ = "unknown"
