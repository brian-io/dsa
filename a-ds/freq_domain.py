import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.widgets import Slider, Button, RadioButtons
import matplotlib.colors as colors

class InteractiveSpectrum:
    def __init__(self):
        # Set up the figure
        self.fig = plt.figure(figsize=(15, 14))
        gs = GridSpec(5, 2, height_ratios=[1, 1, 1, 1.5, 0.5])
        
        # Initialize parameters
        self.fs = 1000  # sampling frequency
        self.t = np.linspace(0, 2, 2 * self.fs)
        self.frequencies = [5, 15, 30]
        self.amplitudes = [1.0, 0.5, 0.25]
        
        # Create main plotting axes
        self.ax_time = self.fig.add_subplot(gs[0, :])
        self.ax_mag_linear = self.fig.add_subplot(gs[1, 0])
        self.ax_mag_db = self.fig.add_subplot(gs[1, 1])
        self.ax_phase = self.fig.add_subplot(gs[2, :])
        self.ax_spectrogram = self.fig.add_subplot(gs[3, :])
        
        # Create controls area
        self.ax_controls = self.fig.add_subplot(gs[4, :])
        self.ax_controls.set_visible(False)
        
        # Add sliders for frequency components
        slider_color = 'lightgoldenrodyellow'
        self.freq_sliders = []
        self.amp_sliders = []
        
        for i in range(3):
            # Frequency slider
            ax_freq = plt.axes([0.2, 0.05 + i*0.03, 0.3, 0.02], facecolor=slider_color)
            freq_slider = Slider(ax_freq, f'Freq {i+1}', 1, 50, 
                               valinit=self.frequencies[i])
            self.freq_sliders.append(freq_slider)
            
            # Amplitude slider
            ax_amp = plt.axes([0.6, 0.05 + i*0.03, 0.3, 0.02], facecolor=slider_color)
            amp_slider = Slider(ax_amp, f'Amp {i+1}', 0, 1, 
                              valinit=self.amplitudes[i])
            self.amp_sliders.append(amp_slider)
            
            freq_slider.on_changed(self.update)
            amp_slider.on_changed(self.update)
        
        # Add window function selection
        rax = plt.axes([0.02, 0.05, 0.15, 0.15])
        self.window_radio = RadioButtons(rax, ('rectangular', 'hamming', 'hanning', 'blackman'),
                                       active=0)
        self.window_radio.on_clicked(self.update)
        
        # Initial plot
        self.update(None)
        
    def generate_signal(self):
        signal = np.zeros_like(self.t)
        for f, a in zip(self.frequencies, self.amplitudes):
            signal += a * np.sin(2 * np.pi * f * self.t)
        return signal
    
    def apply_window(self, data):
        window_name = self.window_radio.value_selected
        if window_name == 'rectangular':
            return data
        elif window_name == 'hamming':
            return data * np.hamming(len(data))
        elif window_name == 'hanning':
            return data * np.hanning(len(data))
        else:  # blackman
            return data * np.blackman(len(data))
    
    def update(self, _):
        # Update frequencies and amplitudes from sliders
        self.frequencies = [s.val for s in self.freq_sliders]
        self.amplitudes = [s.val for s in self.amp_sliders]
        
        # Generate signal
        signal = self.generate_signal()
        
        # Clear all axes
        for ax in [self.ax_time, self.ax_mag_linear, self.ax_mag_db, 
                  self.ax_phase, self.ax_spectrogram]:
            ax.clear()
        
        # Apply selected window
        windowed_signal = self.apply_window(signal)
        
        # Compute FFT
        n = len(self.t)
        fft_result = np.fft.fft(windowed_signal)
        freq = np.fft.fftfreq(n, 1/self.fs)
        
        # Compute magnitude and phase
        positive_freq_mask = freq >= 0
        freq = freq[positive_freq_mask]
        magnitude = np.abs(fft_result)[positive_freq_mask]
        phase = np.angle(fft_result, deg=True)[positive_freq_mask]
        
        # Normalize magnitude
        magnitude = magnitude / n * 2
        
        # Time domain plot
        self.ax_time.plot(self.t[:200], signal[:200], 'b-', label='Signal')
        self.ax_time.set_title('Time Domain Signal (First 200 samples)')
        self.ax_time.set_xlabel('Time (s)')
        self.ax_time.set_ylabel('Amplitude')
        self.ax_time.grid(True)
        self.ax_time.legend()
        
        # Magnitude plots
        self.ax_mag_linear.plot(freq, magnitude, 'r-')
        self.ax_mag_linear.set_title('Magnitude Spectrum (Linear)')
        self.ax_mag_linear.set_xlabel('Frequency (Hz)')
        self.ax_mag_linear.set_ylabel('Magnitude')
        self.ax_mag_linear.grid(True)
        self.ax_mag_linear.set_xlim(0, 50)
        
        magnitude_db = 20 * np.log10(magnitude + 1e-10)
        self.ax_mag_db.plot(freq, magnitude_db, 'g-')
        self.ax_mag_db.set_title('Magnitude Spectrum (dB)')
        self.ax_mag_db.set_xlabel('Frequency (Hz)')
        self.ax_mag_db.set_ylabel('Magnitude (dB)')
        self.ax_mag_db.grid(True)
        self.ax_mag_db.set_xlim(0, 50)
        
        # Phase plot
        self.ax_phase.plot(freq, phase, 'm-')
        self.ax_phase.set_title('Phase Spectrum')
        self.ax_phase.set_xlabel('Frequency (Hz)')
        self.ax_phase.set_ylabel('Phase (degrees)')
        self.ax_phase.grid(True)
        self.ax_phase.set_xlim(0, 50)
        
        # Spectrogram
        nperseg = 256
        self.ax_spectrogram.specgram(signal, Fs=self.fs, NFFT=nperseg, 
                                   noverlap=nperseg//2, cmap='viridis')
        self.ax_spectrogram.set_title('Spectrogram')
        self.ax_spectrogram.set_xlabel('Time (s)')
        self.ax_spectrogram.set_ylabel('Frequency (Hz)')
        self.ax_spectrogram.set_ylim(0, 50)
        
        plt.tight_layout()
        self.fig.canvas.draw_idle()

# Create and show the interactive plot
interactive_plot = InteractiveSpectrum()
plt.show()

# Print instructions
print("\nInteractive Features:")
print("1. Use sliders to adjust frequency and amplitude of each component")
print("2. Select different window functions using radio buttons")
print("3. Observe real-time updates in all plots")
print("\nVisualization Components:")
print("- Time domain signal (top)")
print("- Magnitude spectrum in linear and dB scales (middle)")
print("- Phase spectrum")
print("- Spectrogram showing time-frequency relationship")
print("\nWindow Functions Available:")
print("- Rectangular (no windowing)")
print("- Hamming")
print("- Hanning")
print("- Blackman")