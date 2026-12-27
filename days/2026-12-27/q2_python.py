# Day 2026-12-27 · Q2: predict the output
# Write your prediction in day.md BEFORE running this file.
#

tokens = 1200
price_per_1k = 0.5
cost = tokens / 1000 * price_per_1k
flagged = False

print(type(tokens), type(cost))
print(f"Cost: {cost} USD, flagged: {not flagged}")
