from analyzer import (
    calculate_entropy,
    classify_strength,
    estimate_crack_time,
    suggest_improvements
)

def main():
    password = input("Enter password: ")

    entropy = calculate_entropy(password)
    strength = classify_strength(entropy)
    crack_time = estimate_crack_time(entropy)
    suggestions = suggest_improvements(password)

    print("\n--- Analysis ---")
    print(f"Entropy: {entropy:.2f} bits")
    print(f"Strength: {strength}")
    print(f"Estimated crack time: {crack_time}")

    if suggestions:
        print("\nSuggestions:")
        for s in suggestions:
            print(f"- {s}")
    else:
        print("\nStrong password. No suggestions needed.")


if __name__ == "__main__":
    main()