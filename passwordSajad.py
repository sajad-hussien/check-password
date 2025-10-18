import string, random
#Sajad-Hussien-Abbas
def strength(p):
    L = len(p)
    lower = any(c.islower() for c in p)
    upper = any(c.isupper() for c in p)
    digit = any(c.isdigit() for c in p)
    symbol = any(c in string.punctuation for c in p)
    kinds = lower + upper + digit + symbol
    if L >= 12 and kinds >= 3:
        return "strong"
    if L >= 8 and kinds >= 2:
        return "medium"
    return "weak"

def suggest(length=12):
    sets = [string.ascii_lowercase, string.ascii_uppercase, string.digits, "!@#$%^&*?-_"]
    chars = [random.choice(s) for s in sets]
    pool = "".join(sets)
    while len(chars) < length:
        chars.append(random.choice(pool))
    random.shuffle(chars)
    return "".join(chars)

def main():
    while True:
        p = input("Enter password (or press Enter to quit): ")
        if p == "":
            print("Goodbye.")
            break
        s = strength(p)
        print("Strength:", s)
        if s != "strong":
            print("Suggested:", suggest())
        print("-" * 30)

if __name__ == "__main__":
    main()
