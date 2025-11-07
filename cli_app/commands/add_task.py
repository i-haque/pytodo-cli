import click
from utils.task import Task
from db.crud import DB
from tabulate import tabulate


@click.command()
@click.argument("title")
@click.option("--p", default=2, type=click.Choice([1, 2]), help="define priority")
def add_task(title: str, p: int):
    "adds a new task to the todo list"
    new_task = Task(title, p)
    db = DB()
    db.create_task(new_task)
    click.echo(
        tabulate([[f"new task - {new_task}, added to list!"]], tablefmt="pretty"))
