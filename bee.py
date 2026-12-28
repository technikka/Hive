class Bee:
    def __init__(self, hive):
        self.current_task = None
        self.hive = hive

    def update(self):
        self.perform_task()

    def perform_task(self):
        if self.current_task is None:
            self.current_task = self.hive.retrieve_task()
        else:
            self.current_task.progress()
            if self.current_task.remaining_time == 0:
                self.current_task = None
