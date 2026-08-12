# Lab 02 State Table

Complete the **prediction** columns before running the scenario.

Configuration: `player_speed=100.0`, `max_dt=0.05`, initial player `(480, 504)`.

| Step | Input and `dt`     | Predicted tick / elapsed / x / y                | Calculation                                                                                                                                                       | Observed result                                 | Difference and correction |
| ---: | ------------------ | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- | ------------------------- |
|    1 | right, 0.05        | tick 1 / elapsed 0.05 / x 485.0 / y 504.0       | dt not clamped (0.05≤0.05). Input (1,0), mag=1, no normalization needed. dx=1×100×0.05=5.0, dy=0. x=480+5=485, y=504+0=504                                        | tick 1 / elapsed 0.05 / x 485.0 / y 504.0       | None — matches.           |
|    2 | right + up, 0.05   | tick 2 / elapsed 0.10 / x 488.5355 / y 500.4645 | dt not clamped. Raw input (1,−1), mag=√2≈1.4142, normalized=(0.7071,−0.7071). dx=0.7071×100×0.05=3.5355, dy=−3.5355. x=485+3.5355=488.5355, y=504−3.5355=500.4645 | tick 2 / elapsed 0.10 / x 488.5355 / y 500.4645 | None — matches.           |
|    3 | left + right, 0.05 | tick 3 / elapsed 0.15 / x 488.5355 / y 500.4645 | left(−1)+right(+1)=0 on x axis → cancels. No y input. dx=0, dy=0. Position unchanged                                                                              | tick 3 / elapsed 0.15 / x 488.5355 / y 500.4645 | None — matches.           |
|    4 | neutral, 0.20      | tick 4 / elapsed 0.20 / x 488.5355 / y 500.4645 | raw dt=0.20 > max_dt=0.05 → clamped_dt=0.05. No directional input regardless of dt → dx=0, dy=0. elapsed=0.15+0.05=0.20 (not 0.35)                                | tick 4 / elapsed 0.20 / x 488.5355 / y 500.4645 | None — matches.           |

Explain why diagonal input must be normalized:

Without normalization, moving right+up sums two full-length unit vectors, $(1,0)+(0,-1)=(1,-1)$, whose magnitude is √2≈1.414 rather than 1. Left uncorrected, a player pressing two keys travels ~41% faster than pressing one, making diagonal movement a strictly dominant (and unrealistic) strategy. Dividing the combined vector by its magnitude rescales it back to length 1 before multiplying by speed and dt, so total displacement per tick is speed-consistent regardless of direction.
