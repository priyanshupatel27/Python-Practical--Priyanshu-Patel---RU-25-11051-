# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 4
# Question No: 4.3
# Program: NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

STORES = ["Store A", "Store B", "Store C", "Store D"]
TAX_RATES = np.array([0.05, 0.10, 0.12, 0.18])  # one rate per store (broadcast across days)


def main():
    rng = np.random.default_rng(seed=42)
    np.set_printoptions(precision=2, suppress=True)

    # 1. Create 120 values, reshape into (30, 4) and (3, 10, 4)
    flat = rng.uniform(50, 500, size=120).round(2)
    matrix = flat.reshape(30, 4)        # 30 days x 4 stores
    weekly = flat.reshape(3, 10, 4)     # 3 weeks x 10 days x 4 stores
    print("Matrix shape:", matrix.shape, "| Weekly view shape:", weekly.shape)

    # 2. Row-wise and column-wise statistics
    print("\nRow-wise totals for first 5 days:", matrix.sum(axis=1)[:5])
    print(f"\n{'Store':<10}{'Sum':>12}{'Mean':>10}{'Std':>10}{'Best day':>12}")
    for j, store in enumerate(STORES):
        column = matrix[:, j]
        print(f"{store:<10}{column.sum():>12.2f}{column.mean():>10.2f}"
              f"{column.std():>10.2f}{column.argmax() + 1:>12}")

    # 3. Slicing and indexing
    week_2 = weekly[1]                  # shape (10, 4)
    store_c = matrix[:, 2]              # all days for Store C
    print("\nWeek 2 slice shape:", week_2.shape)
    print("Store C, days 1-5:", store_c[:5])
    print("Day 10, Store B value:", matrix[9, 1])

    # 4. Boolean indexing: outliers above the 90th percentile
    threshold = np.percentile(matrix, 90)
    outliers = matrix[matrix > threshold]
    print(f"\n90th percentile threshold: {threshold:.2f}")
    print(f"Outliers above threshold: {outliers.size} values -> {outliers}")

    # 5. Broadcasting: percentage share and tax conversion
    share = matrix / matrix.sum(axis=1, keepdims=True) * 100   # (30,4) / (30,1)
    with_tax = matrix * (1 + TAX_RATES)                         # (30,4) * (4,)
    print("\nDay 1 percentage share per store:", share[0])
    print("Day 1 values including store tax:", with_tax[0])

    # 6. Invalid values replaced with medians of valid values (masked)
    corrupted = matrix.copy()
    bad_positions = rng.choice(120, size=6, replace=False)
    corrupted.flat[bad_positions] = np.nan   # missing sensor readings
    corrupted[0, 1] = -999.0                 # impossible negative reading
    invalid = np.isnan(corrupted) | (corrupted < 0)
    masked = np.ma.masked_where(invalid, corrupted)
    medians = np.array([np.median(masked[:, j].compressed()) for j in range(4)])
    cleaned = np.where(invalid, medians, corrupted)   # medians broadcast across rows
    print(f"\nInvalid values found: {invalid.sum()}")
    print("Per-store medians used:", medians)
    print("Cleaned first 3 days:\n", cleaned[:3])
    print("Any invalid values left?", bool(np.isnan(cleaned).any() or (cleaned < 0).any()))


if __name__ == "__main__":
    main()
