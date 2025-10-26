def lz_compress(s):
    compressed = []
    i = 0
    n = len(s)
    chunk_type = 1  # starts with type 1
    
    while i < n:
        if chunk_type == 1:
            # Type 1: direct copy, max length 9
            max_len = min(9, n - i)
            if max_len == 0:
                break
            # Check if next type 2 could be better, but proceed with type 1
            chunk_len = max_len
            # We can't defer type 1 here, so proceed
            chunk_data = s[i:i+chunk_len]
            compressed.append(f"{chunk_len}{chunk_data}")
            i += chunk_len
            chunk_type = 2
        else:
            # Type 2: reference previous data
            best_len = 0
            best_x = 0
            max_possible_len = min(9, n - i)
            # Find the longest possible reference
            for l in range(max_possible_len, 0, -1):
                found = False
                for x in range(1, 10):
                    if i - x >= 0:
                        # Check if the next l characters can be constructed by x back each
                        valid = True
                        for k in range(l):
                            if i + k >= n or s[i + k] != s[i - x + (k % x)]:
                                valid = False
                                break
                        if valid:
                            best_len = l
                            best_x = x
                            found = True
                            break
                if found:
                    break
            if best_len > 0:
                compressed.append(f"{best_len}{best_x}")
                i += best_len
                chunk_type = 1
            else:
                # No reference possible, emit a zero-length type 2 chunk
                compressed.append("0")
                chunk_type = 1
    return ''.join(compressed)

# Test the function with the given input
input_string = "18GE18GE118GE18G4ZBktGGLhqhGhqhGhqHzHzzzzzzzcssmTz6Or1eQMR0n6R0n6RRR6LddddddddddddddD6d"
compressed_output = lz_compress(input_string)
print(compressed_output)