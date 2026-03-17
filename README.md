# Rod-Cutting-Problem-Solver
Rod Cutting Problem Solver
Overview

This Python module implements multiple dynamic programming solutions for the classic Rod Cutting Problem.
The goal is to maximize revenue from cutting a rod of length n given a list of prices for each possible piece length.

The module includes:

Memoized (Top-Down) Approach

Bottom-Up Dynamic Programming

Extended Bottom-Up (with cut positions)

Rod Cutting with Cut Costs

Rod Cutting with Limited Number of Cuts

Features

Memoized Cut Rod

Top-down recursive approach with memoization for optimal revenue.

Bottom-Up Cut Rod

Iterative dynamic programming approach for optimal revenue.

Extended Bottom-Up Cut Rod

Returns both maximum revenue and the cuts used to achieve it.

Rod Cutting with Cost per Cut

Accounts for a fixed cost for each cut made.

Rod Cutting with Limited Cuts

Restricts the number of cuts to at most k.

Functions
memoized_cut_rod(p, n)

Computes maximum revenue for rod length n given price list p.

Uses memoization to store intermediate results.

bottom_up_cut_rod(p, n)

Iterative solution using bottom-up dynamic programming.

extended_bottom_up_cut_rod(p, n)

Returns tuple (max_revenue, cuts) where cuts is a list of piece lengths used.

rod_cutting_cost(prices, n, c)

Computes maximum revenue while subtracting a cut cost c for each cut.

rod_cutting_limited(prices, n, k)

Computes maximum revenue for rod length n using at most k cuts.

Input Format

prices – a list of integers where prices[i] is the value of a rod of length i.

Example: prices = [0, 1, 5, 8, 9]

Index 0 is always 0 (no rod).

n – length of the rod.

c – cost per cut (for rod_cutting_cost).

k – maximum number of cuts allowed (for rod_cutting_limited).

Example Usage
from rod_cutting import rod_cutting_limited

prices = [0, 1, 5, 8, 9]

# Max revenue with at most 1 cut for rod of length 4
print(rod_cutting_limited(prices, 4, 1))  # Output: 9

# Max revenue with at most 2 cuts for rod of length 4
print(rod_cutting_limited(prices, 4, 2))  # Output: 10

# Max revenue with no cuts
prices = [0, 1, 5, 8, 7]
print(rod_cutting_limited(prices, 4, 0))  # Output: 7
Notes

All functions are 0-indexed for Python lists, so prices[0] = 0.

rod_cutting_limited and rod_cutting_cost handle additional constraints beyond standard rod cutting.

Efficient for small to medium rod lengths. For very large rods, dynamic programming may consume significant memory.

Author

Trevor Grafton

Implements multiple dynamic programming variants for the rod cutting problem.

Useful for algorithm practice, optimization studies, and teaching DP concepts.
