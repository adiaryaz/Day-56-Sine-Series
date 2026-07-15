import math


def factorial(n):
    """
    Calculate the factorial of a number.

    Parameters:
        n (int): A non-negative integer.

    Returns:
        int: The factorial of n.
    """
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def sine_series(x, terms):
    """
    Calculate the sine of x using the Taylor series.

    Parameters:
        x (float): Angle in radians.
        terms (int): Number of terms in the series.

    Returns:
        float: Approximation of sin(x).
    """
    sine_sum = 0

    for i in range(terms):
        power = 2 * i + 1
        sign = (-1) ** i
        term = sign * (x ** power) / factorial(power)
        sine_sum += term

    return sine_sum


# Main Program
angle_degrees = float(input("Enter the angle in degrees: "))
terms = int(input("Enter the number of terms: "))

angle_radians = math.radians(angle_degrees)

sine_sum = sine_series(angle_radians, terms)

print(f"The sum of the sine series for {angle_degrees}° is: {sine_sum}")