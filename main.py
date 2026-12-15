import os
from math import gcd, isqrt

P = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def prime(n):
    # Miller-Rabin to the first 12 primes is exact below 3.18e23.
    # Caller guarantees n > 37 and coprime to P.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in P:
        x = pow(a, d, n)
        if 1 < x < n - 1:
            for _ in range(s - 1):
                x = x * x % n
                if x == n - 1:
                    break
            else:
                return False
    return True


def rho(n):
    # Pollard-Brent; the next constant is tried if a run closes
    # without splitting n.
    for c in range(1, 99):
        y = 2
        r = q = g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g


def sigma(n):
    f = {}

    def fac(m, e=1):
        for p in P:
            if m == 1:
                return
            if p * p > m:
                f[m] = f.get(m, 0) + e
                return
            while m % p == 0:
                f[p] = f.get(p, 0) + e
                m //= p
        if m > 1:
            if prime(m):
                f[m] = f.get(m, 0) + e
            else:
                r = isqrt(m)
                if r * r == m:
                    fac(r, 2 * e)
                else:
                    d = rho(m)
                    fac(d, e)
                    fac(m // d, e)

    fac(n)
    t = 1
    for p, e in f.items():
        t *= (p ** (e + 1) - 1) // (p - 1)
    return t


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    cache = {}
    lines = []
    for v in nums[1:nums[0] + 1]:
        if v not in cache:
            cache[v] = sigma(v)
        lines.append(str(cache[v]))
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
