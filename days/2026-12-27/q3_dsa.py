# Day 2026-12-27 · Q3: count access decisions
#
# You get a list of access decisions from a log.
# Return a dict that counts how many times each decision appears.
#
# Input:  ["allow", "deny", "allow", "allow", "deny"]
# Output: {"allow": 3, "deny": 2}


def count_decisions(decisions):
    counts = {}                      # decision -> times seen
    for decision in decisions:       # each item is a string
        if decision in counts:       # seen before?
            counts[decision] += 1    # add one
        else:
            counts[decision] = 1     # first time: start at 1
    return counts


if __name__ == "__main__":
    result = count_decisions(["allow", "deny", "allow", "allow", "deny"])
    print(result)
    print("PASS" if result == {"allow": 3, "deny": 2} else "FAIL")
