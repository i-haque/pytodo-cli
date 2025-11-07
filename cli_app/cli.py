import click

from commands import add_task, get_task, update_task, delete_task


@click.group()
def cli():
    pass


cli.add_command(add_task.add_task)
cli.add_command(get_task.get_tasks)
cli.add_command(update_task.update_task)
cli.add_command(delete_task.delete_task)

if __name__ == "__main__":
    cli()
