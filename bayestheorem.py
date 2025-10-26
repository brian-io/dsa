import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

class BayesianEstimation:
    def __init__(self, prior_mean, prior_std):
        """
        Initialize Bayesian estimation with prior distribution
        
        :param prior_mean: Mean of the prior distribution
        :param prior_std: Standard deviation of the prior distribution
        """
        self.prior_mean = prior_mean
        self.prior_std = prior_std
    
    def update_posterior(self, observations, measurement_std):
        """
        Update posterior distribution using new observations
        
        :param observations: Array of observed data points
        :param measurement_std: Standard deviation of measurements
        :return: Posterior mean and standard deviation
        """
        # Number of observations
        n = len(observations)
        
        # Calculate sample mean
        sample_mean = np.mean(observations)
        
        # Compute posterior parameters
        posterior_variance = 1 / ((1 / self.prior_std**2) + (n / measurement_std**2))
        posterior_mean = posterior_variance * ((self.prior_mean / self.prior_std**2) + 
                                               (n * sample_mean / measurement_std**2))
        
        return posterior_mean, np.sqrt(posterior_variance)
    
    def plot_distributions(self, prior, posterior):
        """
        Visualize prior and posterior distributions
        
        :param prior: Prior distribution parameters (mean, std)
        :param posterior: Posterior distribution parameters (mean, std)
        """
        x = np.linspace(-10, 10, 200)
        
        # Prior distribution
        prior_dist = stats.norm.pdf(x, prior[0], prior[1])
        
        # Posterior distribution
        posterior_dist = stats.norm.pdf(x, posterior[0], posterior[1])
        
        plt.figure(figsize=(10, 6))
        plt.plot(x, prior_dist, label='Prior Distribution', linestyle='--')
        plt.plot(x, posterior_dist, label='Posterior Distribution')
        plt.title('Prior vs Posterior Distribution')
        plt.xlabel('Parameter Value')
        plt.ylabel('Probability Density')
        plt.legend()
        plt.show()

# Example usage
def demonstration():
    # Initial prior: belief about parameter
    prior_mean = 32
    prior_std = 0.5
    
    # Measurement standard deviation
    measurement_std = 1.45
    
    # Create Bayesian estimation instance
    bayes_est = BayesianEstimation(prior_mean, prior_std)
    
    # Simulate observations
    observations = [1.5, 2.3, 1.7, 2.1]
    
    # Update posterior
    posterior_mean, posterior_std = bayes_est.update_posterior(
        observations, 
        measurement_std
    )
    
    # Visualize distributions
    bayes_est.plot_distributions(
        prior=(prior_mean, prior_std),
        posterior=(posterior_mean, posterior_std)
    )
    
    print(f"Prior Mean: {prior_mean}")
    print(f"Prior Std: {prior_std}")
    print(f"Posterior Mean: {posterior_mean}")
    print(f"Posterior Std: {posterior_std}")

# Run demonstration
demonstration()