def linear_convolution(x, h):
    # x is input signal, h is impulse response
    N = len(x)
    M = len(h)
    y = [0] * (N + M - 1)  # Output length is N+M-1
    
    for n in range(len(y)):
        for k in range(N):
            if n-k >= 0 and n-k < M:
                y[n] += x[k] * h[n-k]
    return y

# Example usage
x = [1, 2, 1]           # Input signal
h = [0.5, 0.5]          # Impulse response (simple averaging filter)
y = linear_convolution(x, h)
print(y)  # Will output [0.5, 1.5, 1.5, 0.5]

