from typing import Callable, Any
from hashlib import md5
from random import random
from .defines import Status


def hash_random() -> str:
    return md5(str(random()).encode()).hexdigest()


def callbackWarper(callback: Callable[[Any], None] | None, status: dict[str, Any]):
    def func(arg: Any):
        if callback is not None:
            callback(arg)
        nonlocal status
        status["status"] = Status.FREE
    return func
