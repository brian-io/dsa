def run_length_encode(s):
    if not s:
        return ''
    
    encoded = []
    current_char = s[0]
    current_count = 1
    
    for char in s[1:]:
        if char == current_char:
            current_count += 1
            # When count reaches 9, create a run and continue
            if current_count == 9:
                encoded.append(f'9{current_char}')
                current_count = 1
        else:
            # Append the previous run
            encoded.append(f'{current_count}{current_char}')
            current_char = char
            current_count = 1
    
    # Append the final run
    encoded.append(f'{current_count}{current_char}')
    
    return ''.join(encoded)

# Input string
s = "GG6666666666666SSSSSSSSSSSStttttttBBBBBBBBBBB2222223FJJEEEEE"

# Encode and print
result = run_length_encode(s)
print(result)