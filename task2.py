import numpy as np
import scipy.integrate as spi

# Function definition
def f(x):
    return x ** 2

# Monte Carlo method for calculating the integral
def monte_carlo_integral(func, a, b, num_points=100000):
    # Bounding rectangle:
    # x from a to b
    # y from 0 to max(f(x)) on this interval. Since x^2 is increasing, max is f(b)
    y_min = 0
    y_max = func(b)
    
    # Generating random points
    x_rand = np.random.uniform(a, b, num_points)
    y_rand = np.random.uniform(y_min, y_max, num_points)
    
    # Number of points under the curve
    points_under_curve = np.sum(y_rand <= func(x_rand))
    
    # Area of the bounding rectangle
    box_area = (b - a) * (y_max - y_min)
    
    # Integral value based on the ratio of areas
    integral_area = box_area * (points_under_curve / num_points)
    return integral_area

if __name__ == "__main__":
    a = 0  # Lower bound
    b = 2  # Upper bound
    
    print("--- Calculating the integral of f(x) = x^2 from 0 to 2 ---")
    
    # 1. Exact analytical value: The integral of x^2 is (x^3)/3. For [0,2] this is 8/3 = 2.666666...
    exact_value = (b**3 / 3) - (a**3 / 3)
    print(f"Exact analytical value: {exact_value:.6f}")
    
    # 2. Check using SciPy quad
    quad_result, quad_error = spi.quad(f, a, b)
    print(f"Result from SciPy's quad function: {quad_result:.6f} (error: {quad_error})")
    
    # 3. Monte Carlo method with different number of points
    experiments = [1000, 10000, 100000, 1000000]
    print("\n--- Monte Carlo method results ---")
    for n in experiments:
        mc_result = monte_carlo_integral(f, a, b, n)
        absolute_error = abs(mc_result - exact_value)
        print(f"Points: {n:7d} | Result: {mc_result:.6f} | Absolute error: {absolute_error:.6f}")