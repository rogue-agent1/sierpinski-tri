#!/usr/bin/env python3
"""Sierpinski Triangle - Generate via chaos game and recursive subdivision."""
import sys, random

def chaos_game(iterations=10000, size=60, seed=42):
    random.seed(seed)
    vertices = [(size//2, 0), (0, size-1), (size-1, size-1)]
    x, y = random.choice(vertices)
    grid = [[" "]*size for _ in range(size)]
    for _ in range(iterations):
        vx, vy = random.choice(vertices)
        x = (x + vx) // 2; y = (y + vy) // 2
        if 0 <= y < size and 0 <= x < size: grid[y][x] = "*"
    return grid

def recursive(depth, size=64):
    grid = [[" "]*size for _ in range(size)]
    def fill(x, y, s, d):
        if d == 0:
            for dy in range(s):
                for dx in range(s):
                    if dy + y < size and dx + x < size: grid[dy+y][dx+x] = "*"
            return
        hs = s // 2
        fill(x + hs // 2, y, hs, d - 1)
        fill(x, y + hs, hs, d - 1)
        fill(x + hs, y + hs, hs, d - 1)
    fill(0, 0, size, depth)
    return grid

def pascals_triangle(rows=32):
    grid = [[" "]*(rows*2) for _ in range(rows)]
    row = [1]
    for r in range(rows):
        for i, v in enumerate(row):
            if v % 2: grid[r][rows - r + i * 2] = "*"
        row = [1] + [row[i]+row[i+1] for i in range(len(row)-1)] + [1]
    return grid

def render(grid):
    return "\n".join("".join(r).rstrip() for r in grid)

def main():
    method = sys.argv[1] if len(sys.argv) > 1 else "chaos"
    print(f"=== Sierpinski Triangle ({method}) ===\n")
    if method == "recursive":
        grid = recursive(4, 32)
    elif method == "pascal":
        grid = pascals_triangle(32)
    else:
        grid = chaos_game(15000, 40)
    print(render(grid))

if __name__ == "__main__":
    main()
