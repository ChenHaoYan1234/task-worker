import typing

from .defines import Status, Task
from .taskWorker import WorkerThread


class WorkerPoolThread(object):
    def __init__(self, workerCount: int = 1, prefix: str = "PoolWorker") -> None:
        self._prefix = prefix
        self.workerCount = workerCount
        workers: list[WorkerThread] = []
        for i in range(workerCount):
            workers.append(WorkerThread(f"{prefix}{i}"))
        self.workers = workers
        self.__closed = False

    def __getattribute__(self, __name: str) -> typing.Any:
        try:
            int(__name[len(self._prefix):])
        except:
            return object.__getattribute__(self, __name)
        else:
            if self._prefix in __name:
                id = int(__name[len(self._prefix):])
                return self.workers[id]

    def put(self, task: Task):
        for worker in self.workers:
            if worker.status == Status.FREE:
                worker.put(task)
                break

    @property
    def closed(self):
        return self.__closed

    def close(self):
        if self.__closed == False:
            for worker in self.workers:
                worker.close()
            self.__closed = True
        else:
            raise Exception()
