import threading
import time


from snake_game import Direction, Game, GameState


class TestThreading:
    def test_game_loop_thread(self):
        game = Game(20, 20)
        stop_event = threading.Event()
        updates = [0]

        def game_loop():
            while not stop_event.is_set():
                game.update()
                updates[0] += 1
                if game.get_state() == GameState.GAME_OVER:
                    game.restart()
                time.sleep(0.01)

        thread = threading.Thread(target=game_loop)
        thread.start()
        time.sleep(0.5)
        stop_event.set()
        thread.join(timeout=1)

        print(f"\nОбновлений за 0.5 сек: {updates[0]}")

        assert not thread.is_alive()
        assert updates[0] > 10

    def test_concurrent_input(self):
        game = Game(20, 20)
        errors = []

        def input_loop(direction, count):
            try:
                for _ in range(count):
                    game.handle_input(direction)
            except Exception as e:
                errors.append(e)

        threads = [
            threading.Thread(target=input_loop, args=(Direction.UP, 100)),
            threading.Thread(target=input_loop, args=(Direction.DOWN, 100)),
            threading.Thread(target=input_loop, args=(Direction.LEFT, 100)),
            threading.Thread(target=input_loop, args=(Direction.RIGHT, 100)),
        ]

        for t in threads:
            t.start()
        for t in threads:
            t.join()

        assert len(errors) == 0
        assert game.get_state() in [GameState.RUNNING, GameState.GAME_OVER]

    def test_concurrent_updates(self):
        game = Game(20, 20)
        errors = []

        def update_loop():
            try:
                for _ in range(100):
                    game.update()
                    if game.get_state() == GameState.GAME_OVER:
                        break
            except Exception as e:
                errors.append(e)

        threads = [threading.Thread(target=update_loop) for _ in range(4)]

        for t in threads:
            t.start()
        for t in threads:
            t.join()

        assert len(errors) == 0

    def test_thread_safety_restart(self):
        game = Game(20, 20)
        errors = []

        def restart_loop():
            try:
                for _ in range(50):
                    game.restart()
            except Exception as e:
                errors.append(e)

        threads = [threading.Thread(target=restart_loop) for _ in range(3)]

        for t in threads:
            t.start()
        for t in threads:
            t.join()

        assert len(errors) == 0
        assert game.get_state() == GameState.RUNNING


class TestGameLoop:
    def test_game_loop_with_fps(self):
        game = Game(20, 20)
        target_fps = 60
        frame_time = 1.0 / target_fps
        frames = 0
        duration = 0.5

        start = time.perf_counter()
        while time.perf_counter() - start < duration:
            frame_start = time.perf_counter()

            game.update()
            if game.get_state() == GameState.GAME_OVER:
                game.restart()

            frames += 1
            elapsed = time.perf_counter() - frame_start
            if elapsed < frame_time:
                time.sleep(frame_time - elapsed)

        actual_fps = frames / duration
        print(f"\nЦелевой FPS: {target_fps}, Фактический: {actual_fps:.1f}")

        assert actual_fps >= target_fps * 0.9

    def test_no_deadlock(self):
        game = Game(20, 20)
        lock = threading.Lock()
        completed = [False]

        def worker():
            with lock:
                for _ in range(100):
                    game.update()
            completed[0] = True

        thread = threading.Thread(target=worker)
        thread.start()
        thread.join(timeout=5)

        assert completed[0] is True
