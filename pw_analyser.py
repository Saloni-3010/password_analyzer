import re
import hashlib
import os

DB_FILE = "old_passwords.txt"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def load_old_passwords():
    if not os.path.exists(DB_FILE):
        return set()
    with open(DB_FILE, "r") as f:
        return set(f.read().splitlines())


def save_password(hashed_pw):
    with open(DB_FILE, "a") as f:
        f.write(hashed_pw + "\n")


def check_strength(password):
    score = 0
    remarks = []

    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        remarks.append("Password is too short (min 8 characters).")

    # Complexity checks
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        remarks.append("Add lowercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        remarks.append("Add numbers.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        remarks.append("Add special symbols.")

    # Final rating
    if score >= 6:
        rating = "Very Strong"
    elif score >= 4:
        rating = "Strong"
    elif score >= 3:
        rating = "Medium"
    else:
        rating = "Weak"

    return rating, remarks


def suggest_password():
    return "Try something like: S@fe" + str(os.urandom(2).hex()) + "Pass!"


def main():
    print("=== Password Strength Analyzer ===")

    password = input("Enter your password: ")
    hashed_pw = hash_password(password)

    old_passwords = load_old_passwords()

    # Check uniqueness
    if hashed_pw in old_passwords:
        print("❌ This password was used before. Choose a new one.")
        return

    rating, remarks = check_strength(password)

    print(f"\nPassword Strength: {rating}")

    if remarks:
        print("Suggestions to improve:")
        for r in remarks:
            print("-", r)

    if rating in ["Weak", "Medium"]:
        print(suggest_password())

    # Save password
    save_password(hashed_pw)
    print("\n✅ Password saved securely (hashed).")

if __name__ == "__main__":
    main()
