import sqlite3
from utils.task import Task
from typing import List


class DB:
    def __init__(self):
        with sqlite3.connect("todo.db") as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tasks(
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    status TEXT NOT NULL
                )
            ''')

    def get_db_table_schema(self) -> None:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            print(cursor.execute(
                '''SELECT sql FROM sqlite_schema WHERE type = 'table' AND name = 'tasks';''').fetchone()[0])

    def create_task(self, task: Task) -> None:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            new_task_query: str = f"INSERT INTO tasks(id, title, priority, status) VALUES (?, ?, ?, ?)"
            cursor.execute(new_task_query, (task.id, task.title,
                           task.priority, "pending"))
            conn.commit()

    def read_tasks(self) -> List[str]:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            rows = cursor.execute("SELECT * FROM tasks").fetchall()
            return list(rows)

    def read_pending_tasks(self) -> List[str]:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            rows = cursor.execute(
                "SELECT * FROM tasks WHERE status = 'pending'").fetchall()
            return list(rows)

    def read_completed_tasks(self) -> List[str]:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            rows = cursor.execute(
                "SELECT * FROM tasks WHERE status = 'completed'").fetchall()
            return list(rows)

    def update_task(self, id: str, column: str, priority=None, status=None) -> int:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            update_query = f"UPDATE tasks SET {column} = ? WHERE id = ?"
            if column == "priority":
                cursor.execute(update_query, (priority, id))
            elif column == "status":
                cursor.execute(update_query, (status, id))
            conn.commit()
            return cursor.rowcount

    def delete_task(self, id: str) -> int:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            delete_task_query = "DELETE FROM tasks WHERE id = ?"
            cursor.execute(delete_task_query, (id,))
            conn.commit()
            return cursor.rowcount

    def delete_completed_tasks(self) -> int:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tasks WHERE status = 'completed'")
            conn.commit()
            return cursor.rowcount

    def delete_all_tasks(self) -> None:
        with sqlite3.connect('todo.db') as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tasks")
            conn.commit()

# db = DB()
# print(db.delete_completed_tasks())
