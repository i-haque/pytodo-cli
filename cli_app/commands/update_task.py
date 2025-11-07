import click
from db.crud import DB


@click.command()
@click.argument("id")
@click.option("--p", "priority", type=click.Choice(["low", "high"]), help="changes priority of a task")
@click.option("--s", "status", type=click.Choice(["pending", "completed"]), help="changes status of a task")
def update_task(id: str, priority: str, status: str):
    "updates a task"
    db = DB()
    if not priority and not status:
        raise click.UsageError("either --p or --s must be provided!")
    if priority and status:
        raise click.UsageError("--p and --s can't be used together!")
    if priority:
        rows = db.update_task(id, column="priority", priority=priority)
        if not rows:
            click.echo("no task found with that id!")
    if status:
        rows = db.update_task(id, column="status", status=status)
        if not rows:
            click.echo("no task found with that id!")
    click.echo("task updated!")
