from enum import Enum


class RouterResult(Enum):
    NOT_HANDLED = 0
    HANDLED = 1
    EXIT = 2