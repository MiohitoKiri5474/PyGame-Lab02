"""Write at least two focused tests before submitting Lab 02."""

import unittest

from star_sprout_lab import InputState, initial_state, step


class StudentLab02Tests(unittest.TestCase):
    def test_single_axis_displacement_equals_speed_times_bounded_dt(self) -> None:
        before = initial_state(seed=42)
        after = step(before, InputState(right=True), 0.01)

        expected_dx = before.player.speed * 0.01
        self.assertAlmostEqual(after.player.x - before.player.x, expected_dx, places=9)
        self.assertEqual(after.player.y, before.player.y)

    def test_pure_step_preserves_input_and_reproduces_same_snapshot(self) -> None:
        seed = 99
        controls = InputState(right=True, up=True)
        dt = 0.02

        before = initial_state(seed=seed)
        before_snapshot = before.snapshot()

        after = step(before, controls, dt)

        # Purity: calling step() must not mutate the World passed in.
        self.assertEqual(before.snapshot(), before_snapshot)

        # Repeatability: same seed, same controls, same dt -> same result.
        after_again = step(initial_state(seed=seed), controls, dt)
        self.assertEqual(after.snapshot(), after_again.snapshot())


if __name__ == "__main__":
    unittest.main()
