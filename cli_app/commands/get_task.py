import click
from db.crud import DB
from tabulate import tabulate


@click.command()
@click.option("--p", "pending", is_flag=True, help="shows all pending tasks")
@click.option("--c", "completed", is_flag=True, help="shows all completed tasks")
def get_tasks(pending: bool, completed: bool):
    "shows all tasks"
    db = DB()
    headers = ["id", "title", "priority", "status"]
    tasks = []
    if pending:
        tasks = db.read_pending_tasks()
    elif completed:
        tasks = db.read_completed_tasks()
    else:
        tasks = db.read_tasks()
    if tasks:
        click.echo(tabulate(tasks, headers, tablefmt="pretty"))
    else:
        click.echo(tabulate([["no tasks here!"]], tablefmt="pretty"))
