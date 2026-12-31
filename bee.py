from enum import Enum, auto


class Bee:
    def __init__(self, hive):
        self.age = 0
        self.role = None
        self.current_task = None
        self.hive = hive

    class Role(Enum):
        CELL_CLEANER = auto()
        NURSE = auto()
        HOUSE_BEE = auto()
        GUARD = auto()
        FORAGER = auto()

    def get_role(self):
        if self.age < 3:
            self.role = Bee.Role.CELL_CLEANER
        elif self.age < 11:
            self.role = Bee.Role.NURSE
        elif self.age < 18:
            self.role = Bee.Role.HOUSE_BEE
        elif self.age < 21:
            self.role = Bee.Role.GUARD
        else:
            self.role = Bee.Role.FORAGER

    def _age_in_days(self, world_minutes):
        return round(world_minutes / 1440, 1)

    def update(self, world_minutes):
        self.perform_task()
        self.age = self._age_in_days(world_minutes)
        self.get_role()

    def perform_task(self):
        if self.current_task is None:
            self.current_task = self.hive.retrieve_task()
        else:
            self.current_task.progress()
            if self.current_task.remaining_time == 0:
                self.current_task = None
