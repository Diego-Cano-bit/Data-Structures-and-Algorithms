# Commented by Antigravity
#
# Unique String Permutation Generator
# -----------------------------------
# Recursively generates all UNIQUE permutations of a string `text`.
# It uses a per-level `used` set so that if `text` contains duplicate
# characters (e.g., `'aab'`), the same character is never chosen twice for
# the same position, avoiding duplicate permutations in the output.
#
# Time Complexity:  O(n * n!) in the worst case (all characters distinct)
# Space Complexity: O(n * n!) to store all generated permutations

def permute_string(text, prefix = ''):
    # Base case: no remaining characters left, so `prefix` is a complete permutation.
    if text == '':
        return [prefix]

    results = []
    # Tracks characters already placed at this recursion level to prevent duplicates.
    used = set()
    for i in range(len(text)):
        char = text[i]
        # Skip if this exact character was already branched on at this position.
        if char in used:
            continue
        used.add(char)

        # Build the remaining string without the character at index `i`.
        remaining = text[:i] + text[i + 1:]
        # Recurse with `char` appended to the current `prefix` and collect results.
        results += permute_string(remaining, prefix + char)

    return results