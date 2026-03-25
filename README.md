# Password Analyzer

A password strength analyzer built in Python that evaluates security using entropy calculations and brute-force resistance estimation.

---

## Overview

This project analyzes the strength of a password based on its length and character diversity.
It calculates entropy to estimate how difficult the password is to break and provides suggestions to improve its security.

The tool simulates real-world password evaluation used in cybersecurity contexts.

---

## Features

* Entropy calculation based on character set and length
* Password strength classification (Weak, Medium, Strong)
* Estimated crack time (brute-force simulation)
* Smart suggestions to improve password security
* Detection of weak patterns and poor practices

---

## Technologies

* Python 3
* math (entropy calculation)
* string (character analysis)

---

## Project Structure

```
password-analyzer/
│
├── main.py
├── analyzer.py
└── utils.py
```

---

## Usage

Run the analyzer:

```bash
python main.py
```

---

## Example

```
Enter password: P@ss123

--- Analysis ---
Entropy: 37.45 bits
Strength: Medium
Estimated crack time: 2.15 hours

Suggestions:
- Use at least 12 characters
- Add more special characters
```

---

## How It Works

* The system analyzes the password composition (uppercase, lowercase, digits, symbols)
* Calculates entropy using the formula:

```
entropy = length × log2(charset size)
```

* Estimates the number of possible combinations
* Simulates brute-force attack speed to estimate crack time
* Provides recommendations based on security best practices

---

## Security Considerations

* Detects weak patterns such as short length or limited character diversity
* Encourages strong password construction
* Designed for educational purposes in cybersecurity

---

## Future Improvements

* Detection of common and leaked passwords
* Pattern recognition (e.g., sequences, repetitions)
* Dictionary-based analysis
* Web interface for better usability
* Integration with real breach datasets

---

## Disclaimer

This tool is intended for educational purposes only.
