from snake_game import Game
from game_view import GameView
from game_controller import GameController


def main() -> None:
    """Запуск игры."""
    model = Game(20, 20)
    view = GameView(20, 20)
    controller = GameController(model, view, fps=10)
    controller.run()


if __name__ == "__main__":
    main()
