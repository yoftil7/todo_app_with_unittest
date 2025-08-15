import unittest
from unittest.mock import patch
from todo.services import TodoManager


class TestTodoManager(unittest.TestCase):

    def setUp(self):
        self.manager = TodoManager()

    def test_add_and_list(self):
        self.manager.add("first_todo")
        todos = self.manager.list_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0].title, "first_todo")

    def test_duplicate_add(self):
        self.manager.add("buy milk")
        with self.assertRaises(ValueError):
            self.manager.add("buy milk")

    def test_remove(self):
        self.manager.add("buy bread")
        self.manager.remove("buy bread")
        self.assertNotIn("buy milk", self.manager.list_todos())

    def test_remove_nonexistent(self):
        with self.assertRaises(ValueError):
            self.manager.remove("do a back flip")

    def test_mark_done(self):
        self.manager.add("buy the house")
        self.manager.mark_done("buy the house")
        self.assertTrue(self.manager.todos[0].done)

    @patch("todo.services.storage.save")
    def test_save(self, mock_save):
        self.manager.add("study python")
        self.manager.save("todos.json")
        mock_save.assert_called_once()

    @patch(
        "todo.services.storage.load",
        return_value=[{"title": "study python", "done": False}],
    )
    def test_load(self, mock_load):
        self.manager.load("todos.json")
        self.assertEqual(len(self.manager.todos), 1)
        self.assertEqual(self.manager.todos[0].title, "study python")


if __name__ == "__main__":
    unittest.main()
