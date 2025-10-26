def decode_extended_hamming(binary_string):
    # Convert string to list of integers for easier manipulation
    bits = [int(bit) for bit in binary_string]
    n = len(bits)
    
    # Check parity bits
    error_pos = 0
    
    # Check overall parity (position 0)
    overall_parity = sum(bits) % 2
    if overall_parity != 0:
        print("Overall parity check failed")
    
    # Check individual parity bits
    for i in range(1, n):
        if is_power_of_two(i):
            if not check_parity(bits, i):
                error_pos += i
                print(f"Parity check failed at position {i}")
    
    # If error_pos is not 0, there's an error at that position
    if error_pos > 0:
        print(f"Error detected at position {error_pos}")
        # Flip the bit at the error position
        bits[error_pos] = 1 - bits[error_pos]
        print(f"Corrected bitstring: {''.join(str(b) for b in bits)}")
    else:
        print("No errors detected")
    
    # Extract data bits (skipping parity bits)
    data_bits = []
    for i in range(1, n):
        if not is_power_of_two(i):
            data_bits.append(bits[i])
    
    # Convert data bits to decimal (MSB first)
    decimal_value = 0
    for bit in data_bits:
        decimal_value = (decimal_value << 1) | bit
    
    return decimal_value

def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0

def check_parity(bits, parity_pos):
    # Check if parity bit makes the number of 1s even in its coverage
    count = 0
    for i in range(len(bits)):
        # If the bit is 1 and it's covered by this parity bit
        if (i & parity_pos) == parity_pos:
            count += bits[i]
    
    return count % 2 == 0

# The binary string to decode
binary_string = '00010110100101000011001000010111'
decimal_value = decode_extended_hamming(binary_string)
print(f"Decoded decimal value: {decimal_value}")

# Let's verify by printing out each parity bit's coverage
def print_parity_coverage(binary_string):
    bits = [int(bit) for bit in binary_string]
    n = len(bits)
    
    print("Position 0 (overall parity) covers all bits")
    total_ones = sum(bits)
    print(f"Total 1s: {total_ones}, is even: {total_ones % 2 == 0}")
    
    for power in range(5):  # For positions 1, 2, 4, 8, 16
        parity_pos = 2 ** power
        if parity_pos < n:
            covered_positions = []
            covered_ones = 0
            for i in range(n):
                if (i & parity_pos) == parity_pos:
                    covered_positions.append(i)
                    covered_ones += bits[i]
            
            print(f"Position {parity_pos} covers positions: {covered_positions}")
            print(f"1s in coverage: {covered_ones}, is even: {covered_ones % 2 == 0}")

print("\nParity coverage details:")
print_parity_coverage(binary_string)

# Now check if there's an error and fix it
def fix_hamming_code(binary_string):
    bits = [int(bit) for bit in binary_string]
    n = len(bits)
    
    # Find error position
    error_pos = 0
    for i in range(1, n):
        if is_power_of_two(i):
            count = 0
            for j in range(1, n):
                if (j & i) == i:
                    count += bits[j]
            if count % 2 != 0:  # Parity check failed
                error_pos += i
    
    if error_pos > 0:
        print(f"Error detected at position {error_pos}")
        # Flip the bit
        bits[error_pos] = 1 - bits[error_pos]
        corrected = ''.join(str(b) for b in bits)
        
        # Check if overall parity is now correct
        if sum(bits) % 2 != 0:
            print("Overall parity still incorrect after fixing bit")
            # This could mean the error was in the overall parity bit
            bits[0] = 1 - bits[0]
            corrected = ''.join(str(b) for b in bits)
            print(f"Fixed overall parity bit: {corrected}")
        
        print(f"Corrected string: {corrected}")
        return corrected
    else:
        # Check overall parity
        if sum(bits) % 2 != 0:
            print("Only overall parity is incorrect")
            bits[0] = 1 - bits[0]
            corrected = ''.join(str(b) for b in bits)
            print(f"Fixed overall parity bit: {corrected}")
            return corrected
        
        print("No errors detected")
        return binary_string

corrected_string = fix_hamming_code(binary_string)

# Extract data bits from corrected string
def extract_data_bits(binary_string):
    bits = [int(bit) for bit in binary_string]
    data_bits = []
    
    for i in range(1, len(bits)):
        if not is_power_of_two(i):
            data_bits.append(bits[i])
    
    data_string = ''.join(str(b) for b in data_bits)
    decimal_value = int(data_string, 2)
    
    return data_string, decimal_value

data_bits, decimal = extract_data_bits(corrected_string)
print(f"\nExtracted data bits: {data_bits}")
print(f"Decimal value: {decimal}")