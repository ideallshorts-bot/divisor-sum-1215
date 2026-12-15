# divisor-sum-1215

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ideallshorts-bot/divisor-sum-1215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ideallshorts-bot/divisor-sum-1215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for make.fun's "128 Big Numbers Divisor Sum: Fastest Python" bounty:
<https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063>

`main.py` (Python 3.13, standard library only) reads the single case in
`$MAKEFUN_INPUT_DIR` (default `/input`): N up to 128, then N integers below
2^62. It writes sigma(X), the sum of all positive divisors of each X, one
per line to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

Factoring strips the primes up to 37, decides primality with Miller-Rabin
to the first 12 prime bases (exact below 3.18e23), takes perfect squares
apart with an integer square root, and splits the rest with Pollard's rho
in Brent's form (a gcd every 128 steps, the next constant whenever a run
closes without a factor). Sigma is the product of (p^(e+1) - 1) / (p - 1)
over the prime powers, in exact integer arithmetic, with repeats cached.

## Run it

```sh
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
