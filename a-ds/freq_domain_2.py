# Re-import necessary libraries after code reset
import numpy as np
import matplotlib.pyplot as plt

# Define the time variable and signal parameters
fs = 100  # Sampling rate (samples per second)
T = 1   # Duration in seconds
t = np.linspace(0, T, int(fs * T), endpoint=False)  # Time vector

# Define the composite signal: a sum of sine waves with different frequencies
f1, f2, f3 = 1, 3, 5 # Frequencies in Hz
A1, A2, A3 = 1, 1.5, 0.25  # Amplitudes
signal = A1 * np.sin(2 * np.pi * f1 * t - 2469) * np.cos(2 * np.pi * f1 * t) + A2 * np.sin(2 * np.pi * f2 * t) + A3 * np.sin(2 * np.pi * f3 * t) * np.sin(2 * np.pi * f3 * t)

# Compute the Fourier Transform of the signal
freqs = np.fft.fftfreq(len(signal), 1/fs)  # Frequency bins
fft_values = np.fft.fft(signal)  # FFT of the signal

# Get the magnitude of the FFT
magnitude = np.abs(fft_values)

# Plot the time-domain signal
plt.figure(figsize=(14, 5))

# Time domain plot
plt.subplot(1, 2, 1)
plt.plot(t, signal, color="teal")
plt.title("Time-Domain Signal")
plt.xlabel("Time [s]")
plt.ylabel("Amplitude")

# Frequency domain plot
plt.subplot(1, 2, 2)
plt.stem(freqs[:len(freqs)//2], magnitude[:len(magnitude)//2], basefmt=" ", linefmt="purple")
plt.title("Frequency-Domain Decomposition")
plt.xlabel("Frequency [Hz]")
plt.ylabel("Magnitude")

plt.tight_layout()
plt.show()
