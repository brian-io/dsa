def restore_ip_addresses(s):
    def is_valid(segment):
        # Must be <= 255, no leading 0s unless '0'
        return len(segment) == 1 or (segment[0] != '0' and int(segment) <= 255)
    
    def backtrack(start=0, path=[]):
        if len(path) == 4:
            if start == len(s):
                result.append('.'.join(path))
            return
        
        for end in range(start + 1, min(start + 4, len(s) + 1)):
            segment = s[start:end]
            if is_valid(segment):
                backtrack(end, path + [segment])
    
    result = []
    backtrack()
    return result

# Example usage:
input_string = "20018822078"
print(restore_ip_addresses(input_string))
