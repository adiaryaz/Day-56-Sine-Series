# Day-56-Sine-Series

Day 56/100 - Python Program to Find Sum of Sine Series

# Find Sum of Sine Series

A program to calculate the mathematical approximation of the sine function for a given angle using the Taylor series expansion.

## 📝 Description

This program computes the sine of an angle by summing a specified number of terms from the sine Taylor series. The mathematical formula for the sine series is $\sin(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$

The script utilizes a custom recursive `factorial(n)` function to compute the necessary factorial denominator for each mathematical term. The core `sine_series(x, terms)` function uses a `for` loop to efficiently calculate the alternating mathematical sign `(-1)  i` and the odd powers `2 * i + 1` for each successive term in the series, adding each calculated term to a running total. Because the Taylor series fundamentally requires angles to be in radians, the driver code imports the `math` module and uses `math.radians()` to automatically convert the user's degree input before processing the calculation.

---

## 🎯 Problem Statement

### Input:

* **Input 1:** A floating-point number representing the angle in degrees.


* **Input 2:** An integer representing the number of terms to calculate in the series.



### Output:

* A formatted string stating: "The sum of the sine series for [angle_degrees]° is: [sine_sum]".



### Rules:

1. The program must define a recursive function `factorial(n)` with base cases for $0$ and $1$.


2. The program must accept two inputs from the user: the angle in degrees and the number of terms to compute.


3. The angle must be mathematically converted from degrees to radians using the `math` module.


4. The program must define a function `sine_series(x, terms)` to process the Taylor series sum.


5. Inside the function, loop through the specified number of terms, calculating the alternating sign, the exponent, and applying the recursive factorial function to build each term.


6. Return and print the final approximated sum.



---

## 💡 Examples

### Example 1 (Standard Calculation)

**Input:**

```
90
5

```

**Output:**

```
The sum of the sine series for 90.0° is: 1.0000035425842861

```

**Explanation:** $90$ degrees is successfully converted to $\pi / 2$ radians. The program calculates the first 5 terms of the Taylor series, yielding a highly accurate approximation of $\sin(90^\circ)$, which mathematically resolves to $1.0$.

### Example 2 (Fewer Terms)

**Input:**

```
30
2

```

**Output:**

```
The sum of the sine series for 30.0° is: 0.49967417939436376

```

**Explanation:** $30$ degrees is converted to radians. With only 2 terms processed ($x - \frac{x^3}{3!}$), the calculation approximates $\sin(30^\circ)$, which is exactly $0.5$. This demonstrates that generating more terms is required for perfect precision.

### Example 3 (Zero Angle)

**Input:**

```
0
3

```

**Output:**

```
The sum of the sine series for 0.0° is: 0.0

```

**Explanation:** The angle $0$ in degrees is identically $0$ in radians. Since every term in the sine Taylor series involves multiplying by a power of $x$ (which is $0$), the sum safely evaluates and returns precisely $0.0$.

---

## 🚀 How to Use

1. **Clone this repository** (or save the script)

```bash
git clone https://github.com/adiaryaz/Day-56-Sine-Series.git
cd sine-series

```

2. **Run the program**:

```bash
python main.py

```

Enter an angle in degrees and the desired number of terms when prompted to observe how accurately the Taylor series can calculate the sine of that angle.
