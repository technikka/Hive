from data_structures.queue import Queue
from bee import Bee
from task import Task


class Hive:
    def __init__(self):
        self.tasks = Queue()
        self.bees = []
        self.ticks = 0
        self.initialize_bees(9)

    def initialize_bees(self, population_size):
        for _ in range(population_size):
            bee = Bee(self)
            self.bees.append(bee)

    def update_bees(self, world_minutes):
        for bee in self.bees:
            bee.update(world_minutes)

    def retrieve_task(self):
        return self.tasks.dequeue()

    def has_available_tasks(self):
        return not self.tasks.is_empty()

    def update(self, ticks, world_minutes):
        self.generate_tasks(ticks)
        self.update_bees(world_minutes)

    def generate_tasks(self, ticks):
        if (ticks % 2) == 0:
            self.tasks.enqueue(Task(Task.Type.BROOD_FEEDING))
        if (ticks % 3) == 0:
            self.tasks.enqueue(Task(Task.Type.CELL_CLEANING))
        if (ticks % 5) == 0:
            self.tasks.enqueue(Task(Task.Type.NECTAR_FORAGING))
