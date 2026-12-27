from data_structures.queue import Queue
from bee import Bee
from task import Task

class Hive:
    def __init__(self):
        self.tasks = Queue()
        self.bees = []
        self.ticks = 0

    def initialize_bees(self, population_size):
        for _ in range(population_size):
            bee = Bee()
            self.bees.append(bee)

    def update(self, ticks):
         self.generate_tasks(ticks)

    def generate_tasks(self, ticks):
        if (ticks % 2) == 0:
            self.tasks.enqueue(Task(Task.Type.BROOD_FEEDING))
        if (ticks % 3) == 0:
            self.tasks.enqueue(Task(Task.Type.CELL_CLEANING))
        if (ticks % 5) == 0:
            self.tasks.enqueue(Task(Task.Type.NECTAR_FORAGING))
