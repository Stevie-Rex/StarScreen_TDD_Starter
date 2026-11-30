"""StarScreen Cinema ticket booth - MANUAL TESTING ONLY.

Run it with:  python booth.py
Type an age, see the price. Type q to quit.

This version is finished but it has bugs. Your job in Activity 1 is to find
them by testing it by hand against the StarScreen rules in your workbook.
Do not fix this file. You will build a correct version, test by test, in
tickets.py.
"""


def ticket_price(age):
    if age <= 12:
        return 500
    if age < 66:
        return 900
    return 600


def main():
    print("StarScreen Cinema - ticket booth")
    while True:
        entry = input("Age (or q to quit): ").strip()
        if entry.lower() == "q":
            break
        try:
            age = int(entry)
        except ValueError:
            print("  Please type a whole number.")
            continue
        pence = ticket_price(age)
        print(f"  Ticket price: £{pence / 100:.2f}")


if __name__ == "__main__":
    main()
