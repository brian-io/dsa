def vigenere_encrypt(plaintext, keyword):
    # Ensure keyword is uppercase
    keyword = keyword.upper()
    
    # Initialize ciphertext
    ciphertext = []
    
    # Repeat keyword to match plaintext length
    extended_keyword = (keyword * (len(plaintext) // len(keyword) + 1))[:len(plaintext)]
    
    # Encrypt each character
    for p, k in zip(plaintext, extended_keyword):
        # Calculate shift
        shift = ord(k) - ord('A')
        
        # Encrypt character
        encrypted_char = chr((ord(p) - ord('A') + shift) % 26 + ord('A'))
        ciphertext.append(encrypted_char)
    
    # Return as string
    return ''.join(ciphertext)

# Input
plaintext = "LOGINQUEUETRASHPASTEMACRO"
keyword = "RUNTIME"

# Encrypt
result = vigenere_encrypt(plaintext, keyword)
print(result)