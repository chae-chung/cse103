# HW10 (Extra Credit) — Report

**Name: Chaeryn Chung**  
**PID: 200456262**  
**Collaborators (if any; discussion only):**  

## Honor statement (required)

I wrote the analysis code and this report myself. I did **not** use an LLM
(ChatGPT, Copilot, Claude, Gemini, etc.) to generate code, plots, or writeups
for this assignment.

Signature / typed name: Chaeryn Chung Date: 12/01/2026

---

## Summary table

| Dataset | Light / Heavy | Parameters reported | Plot type |
|---------|---------------|---------------------|-----------|
| dataset_1 | Heavy| alpha = 1.49| histogram / log-log CCDF |
| dataset_2 | Heavy| alpha = 1.22| histogram / log-log CCDF|
| dataset_3 | Light| mean = 5.01, std = 1.49 | histogram / log-log CCDF|
| dataset_4 | Light| mean = 4.98, std = 2.87| histogram / log-log CCDF|
| dataset_5 | Light| mean = 2.01, std = 2.03| histogram / log-log CCDF|

---

## dataset_1

- **Classification:** Pareto Distribution
- **Parameters:** alpha = 1.49
- **Brief justification (1–2 sentences):** The R^2 coefficient of linearity for the loglog graph was 0.9995 making the points very close to a straight line which is indicative of a pareto distribution. Also, the histogram shows an incredibly high std(13.8) compared to mean(3.08) which is indicative of a heavy right tail that pareto distributions have along with the histogram with the 1% high left-most values taken out being uniform.
- **Figure:** ![dataset_1](../plots/dataset_1.png)

## dataset_2

- **Classification:** Pareto Distribution
- **Parameters:** alpha = 1.22
- **Brief justification:** The R^2 coefficient of linearity for the loglog graph was 0.99979 making the points very close to an exact line which is indicative of a pareto distribution. Also, the histogram shows an incredibly high std(36.3) compared to mean(4.69) which is indicative of a heavy right tail that pareto distributions have along with the histogram with the 1% high left-most values taken out being uniform.
- **Figure:** ![dataset_2](../plots/dataset_2.png)
 
## dataset_3

- **Classification:** Normal Distribution
- **Parameters:** mean = 5.01, std = 1.49
- **Brief justification:** The distribution is in the shape of a normal distribution with big hump in the middle meaning the majority of the data(should be 68.27%) between the stddev lines along with looking like half of the values falls below the mean. Also there is very much not a heavy tail on this distribution which makes sense as normal distributions are symmetrical.
- **Figure:** ![dataset_3](../plots/dataset_3.png)

## dataset_4

- **Classification:** Uniform Distribution
- **Parameters:** mean = 4.98, std = 2.87
- **Brief justification:** The distribution is the same at every x point which is what a uniform distribution is, that there is am equal density at any x. Looking at the distribution it would be a = 0, b = 10; calculating theoretical mean = $\frac{a+b}{2} = \frac{10}{2} = 5$ which 4.98 approximates; calculating theoretical stddev = $\sqrt{\frac{{b-a}^2}{12}}=\sqrt{\frac{100}{12}}=2.8867$ which 2.87 approximates matching uniform distribution.
- **Figure:** ![dataset_4](../plots/dataset_4.png)

## dataset_5

- **Classification:** Exponential Distribution
- **Parameters:** mean = 2.01, std = 2.03
- **Brief justification:** The distribution looks like a exponential distribution as it has a high left spike that exponentially tapers off, however unlike a pareto distribution the stddev is still close the range of the distribution. Also for exponential distribution the mean and std are the theoretically the same which is seen here with only 0.02 difference between the mean and std.
- **Figure:** ![dataset_5](../plots/dataset_5.png)

---

## Notes on method (optional)

Describe briefly how you estimated \(\alpha\) (tail window used, etc.).
alpha was estimated with 10.4 definition F_X(x) = = x^{-a}, as I already calculated F_X. So I just needed to apply the log to find a = log(F)/-log(x).The mask only masks out the  the tail window just defaults to the lowest value of the set.