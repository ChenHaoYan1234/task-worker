from typing import TypedDict
from multiprocessing.managers import BaseManager
from .base import BaseTaskWorker
from .workerPool import WorkerPoolThread


class PoolDict(TypedDict):
    name: str
    pool: WorkerPoolThread
    workers: list[BaseTaskWorker]


class Setting(object):
    def __init__(self) -> None:
        self.__manager: BaseManager | None = None
        self.__worker_table: dict[str, BaseTaskWorker] = {}
        self.__pool_table: dict[str, PoolDict] = {}

    @property
    def manager(self):
        if isinstance(self.__manager, BaseManager):
            return self.__manager
        else:
            error = ValueError("Manager isn't inited!")
            raise error

    @manager.setter
    def manager(self, value: BaseManager):
        if isinstance(value, BaseManager):
            self.__manager = value
        else:
            error = TypeError("Please input a manager object!")
            raise error

    def register(self, obj: BaseTaskWorker | WorkerPoolThread, name: str):
        if isinstance(obj, BaseTaskWorker):
            self.__worker_table[name] = obj
        elif isinstance(obj, WorkerPoolThread):
            self.__pool_table[name] = {
                "name": name,
                "pool": obj,
                "workers": obj.workers
            }

    def unregister(self, obj: BaseTaskWorker | WorkerPoolThread):
        if isinstance(obj, BaseTaskWorker):
            for key, value in self.__worker_table.items():
                if value == obj:
                    del self.__worker_table[key]
                    break
        elif isinstance(obj, WorkerPoolThread):
            for key, item in self.__pool_table.items():
                if item["pool"] == obj:
                    del self.__pool_table[key]
                    break

    @property
    def worker_table(self):
        return self.__worker_table

    @property
    def pool_table(self):
        return self.__pool_table


_GLOBAL_SETTING = Setting()


def getGlobalSetting():
    return _GLOBAL_SETTING


def setGlobalSetting(setting: Setting):
    if isinstance(setting, Setting):
        global _GLOBAL_SETTING
        _GLOBAL_SETTING = setting
    else:
        error = TypeError("Please input a setting object!")
        raise error
