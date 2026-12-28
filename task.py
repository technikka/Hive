from enum import Enum, auto


class Task:
    def __init__(self, task_type):
        self.type = task_type
        self.duration = self.DEFAULT_DURATIONS[task_type]
        self.remaining_time = self.duration

    class Type(Enum):
        CELL_CLEANING = auto()
        BROOD_FEEDING = auto()
        NECTAR_FORAGING = auto()

    DEFAULT_DURATIONS = {
        Type.CELL_CLEANING: 2,
        Type.BROOD_FEEDING: 1,
        Type.NECTAR_FORAGING: 30,
    }

    def progress(self):
        self.remaining_time = max(0, self.remaining_time - 1)
