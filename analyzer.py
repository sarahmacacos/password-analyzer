import math
import string

def calculate_charset(password):
    charset = 0

    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)

    return charset


def calculate_entropy(password):
    charset = calculate_charset(password)
    if charset == 0:
        return 0
    return len(password) * math.log2(charset)


def classify_strength(entropy):
    if entropy < 28:
        return "Weak"
    elif entropy < 50:
        return "Medium"
    else:
        return "Strong"


def estimate_crack_time(entropy):
    guesses = 2 ** entropy
    guesses_per_second = 1_000_000_000  # 1 bilhão/s

    seconds = guesses / guesses_per_second

    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        return f"{seconds/31536000:.2f} years"


def suggest_improvements(password):
    suggestions = []

    if len(password) < 12:
        suggestions.append("Use at least 12 characters")
    if not any(c.isupper() for c in password):
        suggestions.append("Add uppercase letters")
    if not any(c.islower() for c in password):
        suggestions.append("Add lowercase letters")
    if not any(c.isdigit() for c in password):
        suggestions.append("Include numbers")
    if not any(c in string.punctuation for c in password):
        suggestions.append("Add special characters")

    return suggestions