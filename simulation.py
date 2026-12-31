from hive import Hive


class Simulation:

    MINUTES_PER_TICK = 1

    def __init__(self):
        self.ticks = 0
        self.hive = Hive()

    def update(self):
        self.hive.update(self.ticks, self.elapsed_minutes())
        self.ticks += 1

    def elapsed_minutes(self):
        return self.ticks * self.MINUTES_PER_TICK
