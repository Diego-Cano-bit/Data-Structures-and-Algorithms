# Commented by Antigravity
#
# Non-Repeating Adjacent Permutations Counter (No Repeats Please)
# ---------------------------------------------------------------
# Counts how many permutations of a string `s` have NO identical characters
# placed next to each other. Duplicate characters are treated as distinct
# positions (e.g., for `'aab'`, the two `'a'`s are tracked by index).
#
# Approach (Backtracking with Pruning):
#   - Use a boolean `used` array to mark which character indices are already placed.
#   - Skip any index that is already used or matches `prev_char`.
#   - When `depth == n`, we built a complete valid permutation, so count 1.
#
# Time Complexity:  O(n!) in the worst case (pruned earlier when duplicates repeat)
# Space Complexity: O(n) for the `used` list and recursion call stack

def perm_alone(s):
    # A string of length 0 or 1 has only 1 permutation with no adjacent repeats.
    if len(s) <= 1:
        return 1

    n = len(s)
    # Tracks which character indices are currently included in the path.
    used = [False] * n

    def backtrack(depth, prev_char):
        # Base case: all n characters have been placed without adjacent duplicates.
        if depth == n:
            return 1

        total = 0
        for i in range(n):
            # Skip characters already in use, or equal to the previous character.
            if used[i] or s[i] == prev_char:
                continue
            # Choose: mark index `i` as used and recurse to the next position.
            used[i] = True
            total += backtrack(depth + 1, s[i])
            # Unchoose (backtrack): free index `i` for other branches.
            used[i] = False
        return total

    # Start at depth 0 with no previous character placed yet.
    return backtrack(0, None)