import typer


# Command-line entry point for the greeting application.
def main(
    name: str,
    lastname: str = typer.Option("", help="Фамилия пользователя."),
    formal: bool = typer.Option(False, "--formal", "-f", help="Использовать формальное приветствие."),
) -> None:
    """
    Говорит "Привет" пользователю, опционально используя фамилию и формальный стиль.
    """
    # Select greeting style.
    if formal:
        print(f"Добрый день, {name} {lastname}!")
    else:
        print(f"Привет, {name}!")


# Start the application.
if __name__ == "__main__":
    typer.run(main)
