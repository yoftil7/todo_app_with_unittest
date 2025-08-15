# To-Do List App (with Unit Testing)

A simple command-line To-Do list application built in Python, featuring:

- Task creation, deletion, and listing
- Persistent storage in JSON
- Full test coverage using Python's built-in `unittest` framework

## Features

- Add new tasks
- Mark tasks as complete
- Delete tasks
- View all tasks
- Save and load tasks from a file

## Project Structure

todo_app/
todo/
models.py # Task class
services.py # Task management logic
tests/
test_models.py # Unit tests for Task class
README.md

## Running Tests

python3 -m unittest discover

Requirements
Python 3.8+
No external dependencies (uses built-in Python modules)

## License

This project is licensed under the MIT License.
