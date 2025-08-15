from .models import Todo
from . import storage


class TodoManager:
    def __init__(self):
        self.todos = []

    def add(self, title):
        if any(t.title == title for t in self.todos):
            raise ValueError("Todo already exists")
        self.todos.append(Todo(title))

    def remove(self, title):
        for t in self.todos:
            if t.title == title:
                self.todos.remove(t)
                return
        raise ValueError("Todo does not exist")

    def list_todos(self):
        return self.todos

    def mark_done(self, title):
        for t in self.todos:
            if t.title == title:
                t.mark_done()
                return
            raise ValueError("Todo not found")

    def save(self, filename):
        storage.save(filename, [t.to_dict() for t in self.todos])

    def load(self, filename):
        data = storage.load(filename)
        self.todos = [Todo.from_dict(item) for item in data]
