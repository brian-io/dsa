import numpy as np
import matplotlib.pyplot as plt

def create_sequences():
    # Define the sequences
    unit_sample = np.array([0, 1, 0, 0, 0])  # Unit sample (impulse)
    sequence = np.array([0.5, 1, 0.5, 0.5, 0.5])       # Example sequence
    
    return unit_sample, sequence

def plot_convolution_steps():
    # Create figure
    fig, axes = plt.subplots(4, 2, figsize=(15, 12))
    plt.suptitle('Convolution of Unit Sample with Sequence', fontsize=16)
    
    # Get sequences
    unit_sample, sequence = create_sequences()
    
    # Pad sequences for visualization
    padded_unit = np.pad(unit_sample, (2, 2))
    padded_seq = np.pad(sequence, (2, 2))
    
    # Time points
    time_points = np.arange(-2, len(padded_unit)-2)
    
    # Plot original sequences
    axes[0,0].stem(time_points, padded_unit, basefmt='b-', label='Unit Sample')
    axes[0,0].set_title('Unit Sample δ[n]')
    axes[0,0].grid(True)
    axes[0,0].legend()
    
    axes[0,1].stem(time_points, padded_seq, basefmt='r-', label='Sequence h[n]')
    axes[0,1].set_title('Sequence h[n]')
    axes[0,1].grid(True)
    axes[0,1].legend()
    
    # Compute convolution
    conv_result = np.convolve(unit_sample, sequence, mode='full')
    padded_conv = np.pad(conv_result, (0, 9-len(conv_result)))
    
    # Show steps of convolution
    steps = [
        {'shift': 0, 'title': 'Step 1: Align sequences'},
        {'shift': 1, 'title': 'Step 2: Shift and multiply'},
        {'shift': 2, 'title': 'Step 3: Continue shifting'},
    ]
    
    for i, step in enumerate(steps, 1):
        shift = step['shift']
        shifted_seq = np.roll(padded_seq, shift)
        
        # Plot shifted sequence
        axes[i,0].stem(time_points, padded_unit, basefmt='b-', label='Unit Sample')
        axes[i,0].stem(time_points, shifted_seq, basefmt='r-', label='Shifted h[n]')
        axes[i,0].set_title(step['title'])
        axes[i,0].grid(True)
        axes[i,0].legend()
        
        # Plot partial convolution result
        partial_result = np.zeros_like(padded_conv)
        partial_result[:i+2] = conv_result[:i+2]
        axes[i,1].stem(time_points, partial_result, basefmt='g-', label='y[n]')
        axes[i,1].set_title(f'Partial Convolution Result')
        axes[i,1].grid(True)
        axes[i,1].legend()
    
    # Adjust layout
    plt.tight_layout()
    
    # Print analytical results
    print("\nAnalytical Results:")
    print("Unit Sample length:", len(unit_sample))
    print("Sequence length:", len(sequence))
    print("Convolution length:", len(conv_result))
    print("\nConvolution values:", conv_result)
    
    plt.show()

# Execute the visualization
plot_convolution_steps()