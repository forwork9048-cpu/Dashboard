"""
Investment & Profit/Loss Calculator
Run:  python investment_calculator.py
"""


def ask_float(prompt, default=None, minimum=None):
    """Keep asking until the user enters a valid number."""
    while True:
        raw = input(prompt).strip().replace(",", "")
        if raw == "" and default is not None:
            return default
        try:
            value = float(raw)
        except ValueError:
            print("  Please enter a valid number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
            continue
        return value


def money(x):
    return f"{x:,.2f}"


# ---------------------------------------------------------------- 1
def profit_loss():
    print("\n--- Profit / Loss on a Trade ---")
    buy = ask_float("Buy price per unit: ", minimum=0)
    sell = ask_float("Sell price per unit: ", minimum=0)
    qty = ask_float("Quantity (units/shares): ", minimum=0)
    fee = ask_float("Total fees/commission (default 0): ", default=0, minimum=0)

    invested = buy * qty
    proceeds = sell * qty
    net = proceeds - invested - fee
    roi = (net / invested * 100) if invested else 0
    breakeven = (invested + fee) / qty if qty else 0

    print("\nResult")
    print(f"  Total invested : {money(invested)}")
    print(f"  Total proceeds : {money(proceeds)}")
    print(f"  Fees           : {money(fee)}")
    label = "PROFIT" if net > 0 else "LOSS" if net < 0 else "BREAK-EVEN"
    print(f"  Net {label:<10}: {money(abs(net))}")
    print(f"  Return (ROI)   : {roi:.2f}%")
    print(f"  Break-even price per unit (incl. fees): {money(breakeven)}")


# ---------------------------------------------------------------- 2
def roi_calc():
    print("\n--- ROI & Annualized Return (CAGR) ---")
    initial = ask_float("Initial investment: ", minimum=0.0001)
    final = ask_float("Final value: ", minimum=0)
    years = ask_float("Holding period in years (e.g. 2.5): ", minimum=0.0001)

    gain = final - initial
    roi = gain / initial * 100
    cagr = ((final / initial) ** (1 / years) - 1) * 100

    print("\nResult")
    print(f"  Gain/Loss       : {money(gain)}")
    print(f"  Total ROI       : {roi:.2f}%")
    print(f"  Annualized (CAGR): {cagr:.2f}% per year")


# ---------------------------------------------------------------- 3
def growth_projection():
    print("\n--- Investment Growth Projection (compound) ---")
    principal = ask_float("Starting amount: ", minimum=0)
    monthly = ask_float("Monthly contribution (default 0): ", default=0, minimum=0)
    rate = ask_float("Expected annual return % : ")
    years = int(ask_float("Number of years: ", minimum=1))

    r = rate / 100 / 12  # monthly rate
    balance = principal
    contributed = principal

    print(f"\n{'Year':>4} | {'Contributed':>14} | {'Balance':>14} | {'Earnings':>14}")
    print("-" * 56)
    for year in range(1, years + 1):
        for _ in range(12):
            balance = balance * (1 + r) + monthly
            contributed += monthly
        print(f"{year:>4} | {money(contributed):>14} | {money(balance):>14} | "
              f"{money(balance - contributed):>14}")

    print(f"\n  Final balance  : {money(balance)}")
    print(f"  Total invested : {money(contributed)}")
    print(f"  Total earnings : {money(balance - contributed)}")


# ---------------------------------------------------------------- 4
def portfolio():
    print("\n--- Portfolio Summary (multiple holdings) ---")
    print("Enter each holding. Leave the name blank to finish.\n")
    rows = []
    while True:
        name = input("Name/symbol: ").strip()
        if not name:
            break
        buy = ask_float("  Buy price: ", minimum=0)
        current = ask_float("  Current price: ", minimum=0)
        qty = ask_float("  Quantity: ", minimum=0)
        rows.append((name, buy, current, qty))

    if not rows:
        print("No holdings entered.")
        return

    print(f"\n{'Name':<10} {'Invested':>12} {'Value':>12} {'P/L':>12} {'%':>8}")
    print("-" * 58)
    total_inv = total_val = 0
    for name, buy, cur, qty in rows:
        inv, val = buy * qty, cur * qty
        pl = val - inv
        pct = pl / inv * 100 if inv else 0
        total_inv += inv
        total_val += val
        print(f"{name:<10} {money(inv):>12} {money(val):>12} {money(pl):>12} {pct:>7.2f}%")

    total_pl = total_val - total_inv
    total_pct = total_pl / total_inv * 100 if total_inv else 0
    print("-" * 58)
    print(f"{'TOTAL':<10} {money(total_inv):>12} {money(total_val):>12} "
          f"{money(total_pl):>12} {total_pct:>7.2f}%")


# ---------------------------------------------------------------- main
def main():
    actions = {
        "1": profit_loss,
        "2": roi_calc,
        "3": growth_projection,
        "4": portfolio,
    }
    while True:
        print("\n==============================")
        print("  INVESTMENT CALCULATOR")
        print("==============================")
        print("1. Profit / Loss on a trade")
        print("2. ROI & annualized return (CAGR)")
        print("3. Growth projection (compound interest)")
        print("4. Portfolio summary")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
