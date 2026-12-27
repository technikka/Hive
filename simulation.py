from hive import Hive

class Simulation:
    def __init__(self):
        self.ticks = 0
        self.hive = Hive()

    def update(self):
        self.hive.update(self.ticks)
        self.ticks += 1
