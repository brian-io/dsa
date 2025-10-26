import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

class MCMCSimulation:
    def __init__(self, target_distribution):
        """
        Initialize MCMC simulation
        
        :param target_distribution: Target probability distribution to sample from
        """
        self.target_distribution = target_distribution
    
    def metropolis_hastings(self, num_samples, initial_state, proposal_std):
        """
        Metropolis-Hastings MCMC algorithm
        
        :param num_samples: Number of samples to generate
        :param initial_state: Starting point for the Markov chain
        :param proposal_std: Standard deviation for proposal distribution
        :return: Array of accepted samples
        """
        # Initialize
        current_state = initial_state
        samples = np.zeros(num_samples)
        
        for i in range(num_samples):
            # Propose a new sample
            proposal = current_state + np.random.normal(0, proposal_std)
            
            # Compute acceptance probability
            current_prob = self.target_distribution(current_state)
            proposal_prob = self.target_distribution(proposal)
            
            # Acceptance ratio
            acceptance_ratio = proposal_prob / current_prob
            
            # Accept or reject
            if np.random.random() < acceptance_ratio:
                current_state = proposal
            
            # Store sample
            samples[i] = current_state
        
        return samples
    
    def hamiltonian_monte_carlo(self, num_samples, initial_state, step_size, num_steps):
        """
        Hamiltonian Monte Carlo (HMC) algorithm
        
        :param num_samples: Number of samples to generate
        :param initial_state: Starting point for the Markov chain
        :param step_size: Leap frog integration step size
        :param num_steps: Number of leapfrog steps
        :return: Array of accepted samples
        """
        def potential_energy(x):
            """Negative log probability of target distribution"""
            return -np.log(self.target_distribution(x))
        
        def kinetic_energy(p):
            """Kinetic energy of momentum"""
            return 0.5 * p**2
        
        samples = np.zeros(num_samples)
        current_state = initial_state
        
        for i in range(num_samples):
            # Initial momentum
            momentum = np.random.normal(0, 1)
            
            # Current Hamiltonian
            current_H = potential_energy(current_state) + kinetic_energy(momentum)
            
            # Leapfrog integration
            proposed_state = current_state
            proposed_momentum = momentum
            
            for _ in range(num_steps):
                # Half step for momentum
                proposed_momentum -= 0.5 * step_size * self.gradient(potential_energy, proposed_state)
                
                # Full step for position
                proposed_state += step_size * proposed_momentum
                
                # Half step for momentum
                proposed_momentum -= 0.5 * step_size * self.gradient(potential_energy, proposed_state)
            
            # Proposed Hamiltonian
            proposed_H = potential_energy(proposed_state) + kinetic_energy(-proposed_momentum)
            
            # Metropolis acceptance
            if np.random.random() < np.exp(current_H - proposed_H):
                current_state = proposed_state
            
            samples[i] = current_state
        
        return samples
    
    def gradient(self, func, x, eps=1e-8):
        """
        Compute numerical gradient
        
        :param func: Function to differentiate
        :param x: Point to compute gradient
        :param eps: Small perturbation
        :return: Gradient approximation
        """
        return (func(x + eps) - func(x)) / eps
    
    def visualize_samples(self, samples, true_distribution):
        """
        Visualize MCMC samples
        
        :param samples: Generated MCMC samples
        :param true_distribution: True underlying distribution
        """
        plt.figure(figsize=(12, 5))
        
        # Sample histogram
        plt.subplot(1, 2, 1)
        plt.hist(samples, bins=50, density=True, alpha=0.7, label='MCMC Samples')
        plt.title('MCMC Sample Distribution')
        plt.xlabel('Value')
        plt.ylabel('Density')
        
        # True distribution comparison
        x = np.linspace(min(samples), max(samples), 200)
        true_pdf = [true_distribution(val) for val in x]
        
        plt.subplot(1, 2, 2)
        plt.plot(x, true_pdf, label='True Distribution', color='red')
        plt.hist(samples, bins=50, density=True, alpha=0.7, label='MCMC Samples')
        plt.title('MCMC vs True Distribution')
        plt.xlabel('Value')
        plt.ylabel('Density')
        plt.legend()
        
        plt.tight_layout()
        plt.show()

# Demonstration
def mcmc_demonstration():
    # Define a target distribution (e.g., mixture of Gaussians)
    def target_distribution(x):
        # Mixture of two Gaussians
        return 0.3 * stats.norm.pdf(x, -2, 1) + 0.7 * stats.norm.pdf(x, 2, 1.5)
    
    # Create MCMC simulation
    mcmc = MCMCSimulation(target_distribution)
    
    # Metropolis-Hastings sampling
    mh_samples = mcmc.metropolis_hastings(
        num_samples=10000, 
        initial_state=0, 
        proposal_std=1
    )
    
    # Hamiltonian Monte Carlo sampling
    hmc_samples = mcmc.hamiltonian_monte_carlo(
        num_samples=10000, 
        initial_state=0, 
        step_size=0.1, 
        num_steps=10
    )
    
    # Visualize results
    mcmc.visualize_samples(mh_samples, target_distribution)
    mcmc.visualize_samples(hmc_samples, target_distribution)

# Run demonstration
mcmc_demonstration()