import click
from db.crud import DB


@click.command()
@click.option("--id", help="deletes a task with the given id")
@click.option("--all", "all_tasks", is_flag=True, help="deletes all the tasks")
def delete_task(id: str, all_tasks: bool):
    "deletes tasks"
    db = DB()
    if id and all_tasks:
        raise click.UsageError("--all and --id can't be used together!")
    elif all_tasks:
        db.delete_all_tasks()
        click.echo("all tasks deleted!")
    elif id:
        row_count = db.delete_task(id)
        if row_count:
            click.echo(f"tasks with id: {id} deleted!")
        else:
            click.echo(f"task with id: {id} doesn't exist")
    else:
        raise click.UsageError("please provide --all or --id")
