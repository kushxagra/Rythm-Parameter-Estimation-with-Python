import numpy as np
from scipy.integrate import odeint

class GoodwinOscillator:
    def __init__(self):
        # Default parameters
        self.k2 = 0.1  # mRNA decay
        self.k3 = 1.0  # Protein synthesis
        self.k4 = 0.1  # Protein decay
        self.k5 = 1.0  # Inhibitor synthesis
        self.k6 = 0.1  # Inhibitor decay

    def system_equations(self, state, t, k1, n):
        """
        Defines the differential equations.
        state: [mRNA, Protein, Inhibitor]
        k1: Production rate (controlled by user)
        n:  Cooperativity (controlled by user)
        """
        M, P, Z = state
        
        # The Goodwin Equations
        dM_dt = (k1 / (1 + Z**n)) - (self.k2 * M)
        dP_dt = (self.k3 * M) - (self.k4 * P)
        dZ_dt = (self.k5 * P) - (self.k6 * Z)
        
        return [dM_dt, dP_dt, dZ_dt]

    def run_simulation(self, k1, n, time_points):
        """
        Solves the math for specific time points.
        Returns the Protein concentration (index 1 of solution).
        """
        initial_state = [0.1, 0.1, 0.1]
        
        solution = odeint(
            self.system_equations, 
            initial_state, 
            time_points, 
            args=(k1, n)
        )
        
        # Return only Protein (index 1) to compare with dataset
        return solution[:, 1]