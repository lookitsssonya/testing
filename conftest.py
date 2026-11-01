import pytest

from snake_game import Field, Food, Game, Position, Snake


@pytest.fixture
def empty_game():
    return Game(20, 20)


@pytest.fixture
def small_game():
    return Game(5, 5)


@pytest.fixture
def big_game():
    return Game(100, 100)


@pytest.fixture
def snake():
    return Snake(Position(10, 10))


@pytest.fixture
def food():
    return Food(20, 20)


@pytest.fixture
def field():
    return Field(20, 20)
