def longest_common_prefix(strs: list[str]) -> str:
    # 1. Edge case: if the list has no words, return an empty string right away
    if len(strs) == 0:
        return ""

    # 2. Basket to collect matching letters (avoids slow string concatenation in loops)
    chars = []

    # 3. 'i' tracks which letter position (column) we are checking across all words
    i = 0

    # 4. Loop through every letter position of the first word (strs[0])
    while i < len(strs[0]):
        # Grab the target letter at position 'i' from the first word
        ch = strs[0][i]

        # 5. 'j' tracks which word (row) we are checking; start at 1 since word 0 is our reference
        j = 1

        # 6. Loop through all remaining words in the list
        while j < len(strs):
            # Stop immediately if word 'j' ran out of letters OR its letter at 'i' doesn't match 'ch'
            if i >= len(strs[j]) or strs[j][i] != ch:
                # Glue all collected matching letters together once and exit
                return "".join(chars)

            # Word 'j' matched at position 'i' -> move down to the next word
            j += 1

        # Every word matched 'ch' at position 'i' -> save 'ch' into our basket
        chars.append(ch)

        # Move right to the next letter position
        i += 1

    # 7. If we finished the entire first word with zero mismatches, return the whole first word
    return strs[0]
