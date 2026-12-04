def to_lower_case(s: str) -> str:
    # 1. Create an empty list (basket) to hold our finished characters
    out = []

    # 2. Loop through every character 'ch' in the input string 's'
    for ch in s:
        # 3. Get the secret ASCII number of the current character
        c = ord(ch)

        # 4. Check if 'c' is between 65 ('A') and 90 ('Z')
        if 65 <= c <= 90:
            # It IS uppercase -> add 32 to shift to lowercase, turn back into a letter, and save it
            out.append(chr(c + 32))
        else:
            # It is NOT uppercase (already lowercase, number, space, symbol) -> save as-is
            out.append(ch)

    # 5. Glue all characters in the list into one string and return it
    return "".join(out)
