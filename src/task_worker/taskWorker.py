from multiprocessing import Process, Queue as ProcessQueue
from queue import Queue as ThreadQueue
from threading import Thread
from sys import exit

from .base import BaseTaskWorker
from .defines import Status, Task, Error
from .utils import hash_random, callbackWarper


class WorkerProcess(Process, BaseTaskWorker):
    def __init__(self, name: str = "TaskWorker") -> None:
        self.taskQueue: ProcessQueue = ProcessQueue()
        self.__status = Status.FREE
        self.__name = f"{name}-{hash_random()}"
        from .setting import getGlobalSetting
        getGlobalSetting().register(self, self.__name)
        super().__init__(name=self.__name, daemon=True)

    def put(self, task: Task):
        self.taskQueue.put(task)

    @property
    def status(self):
        return self.__status

    @property
    def name(self):
        return self.__name

    def run(self) -> None:
        while True:
            tk: Task | None = self.taskQueue.get()
            self.__status = Status.PENDING
            if tk is not None:
                task = tk['task']
                args = tk['args']
                kwargs = tk['kwargs']
                callback = tk['callback']
            else:
                self.__status = Status.CLOSED
                return
            try:
                if callback is not None:
                    if (not args is None) and (not kwargs is None):
                        callback(task(*args, **kwargs))
                    elif args is None and (not kwargs is None):
                        callback(task(**kwargs))
                    elif (not args is None) and kwargs is None:
                        callback(task(*args))
                    else:
                        callback(task())
                else:
                    if (not args is None) and (not kwargs is None):
                        task(*args, **kwargs)
                    elif args is None and (not kwargs is None):
                        task(**kwargs)
                    elif (not args is None) and kwargs is None:
                        task(*args)
                    else:
                        task()
            except SystemExit as e:
                exit(e.code)
            except Exception as e:
                error: Error = {
                    'task': task,
                    'args': args,
                    'kwargs': kwargs,
                    'error': e,
                    'callback': callback
                }
                self.__status = Status.ERROR
                self.__error = error
                return
            self.__status = Status.FREE

    def close(self) -> None:
        self.taskQueue.put(None)
        self.join()
        super().close()
        self.__status = Status.CLOSED

    def getError(self):
        if self.__status == Status.ERROR:
            return self.__error
        else:
            return None


class WorkerThread(Thread, BaseTaskWorker):
    def __init__(self, name: str = "TaskWorker") -> None:
        self.taskQueue: ThreadQueue[Task | None] = ThreadQueue()
        self.__status = Status.FREE
        self.__name = f"{name}-{hash_random()}"
        from .setting import getGlobalSetting
        getGlobalSetting().register(self, self.__name)
        super().__init__(name=self.__name, daemon=True)

    def put(self, task: Task):
        self.taskQueue.put(task)

    @property
    def status(self):
        return self.__status

    @property
    def name(self):
        return self.__name

    def run(self) -> None:
        while True:
            tk: Task | None = self.taskQueue.get()
            self.__status = Status.PENDING
            if tk is not None:
                task = tk['task']
                args = tk['args']
                kwargs = tk['kwargs']
                callback = tk['callback']
            else:
                self.__status = Status.CLOSED
                return
            try:
                if callback is not None:
                    if (not args is None) and (not kwargs is None):
                        callback(task(*args, **kwargs))
                    elif args is None and (not kwargs is None):
                        callback(task(**kwargs))
                    elif (not args is None) and kwargs is None:
                        callback(task(*args))
                    else:
                        callback(task())
                else:
                    if (not args is None) and (not kwargs is None):
                        task(*args, **kwargs)
                    elif args is None and (not kwargs is None):
                        task(**kwargs)
                    elif (not args is None) and kwargs is None:
                        task(*args)
                    else:
                        task()
            except SystemExit as e:
                exit(e.code)
            except Exception as e:
                error: Error = {
                    'task': task,
                    'args': args,
                    'kwargs': kwargs,
                    'error': e,
                    'callback': callback
                }
                self.__status = Status.ERROR
                self.__error = error
                return
            self.__status = Status.FREE

    def getError(self):
        if self.__status == Status.ERROR:
            return self.__error
        else:
            return None
