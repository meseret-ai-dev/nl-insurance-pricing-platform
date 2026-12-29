"""Generate synthetic Dutch insurance policy records."""

from datetime import date, timedelta

import numpy as np
import pandas as pd

POLICY_TYPES = ["auto", "home", "liability"]
POLICY_PROBS = [0.50, 0.30, 0.20]

PREMIUM_RANGES_EUR = {
    "auto": (450.0, 1400.0),
    "home": (150.0, 500.0),
    "liability": (50.0, 150.0),
}

DEDUCTIBLE_OPTIONS_EUR = [0, 150, 250, 500]


def generate_policies(
    customers_df: pd.DataFrame,
    n_policies: int = 150,
    seed: int = 42,
) -> pd.DataFrame:
    """Create a DataFrame of insurance policies linked to existing customers.

    Args:
        customers_df: DataFrame containing a 'customer_id' column.
        n_policies: Number of policies to generate.
        seed: Random seed for reproducibility.

    Returns:
        DataFrame with one row per policy.
    """
    rng = np.random.default_rng(seed)
    customer_ids = customers_df["customer_id"].to_numpy()
    base_date = date(2023, 1, 1)

    records = []
    for i in range(1, n_policies + 1):
        policy_type = str(rng.choice(POLICY_TYPES, p=POLICY_PROBS))
        low, high = PREMIUM_RANGES_EUR[policy_type]
        premium = round(float(rng.uniform(low, high)), 2)

        start_offset = int(rng.integers(0, 730))
        start_date = base_date + timedelta(days=start_offset)

        records.append(
            {
                "policy_id": f"POL-{i:06d}",
                "customer_id": str(rng.choice(customer_ids)),
                "policy_type": policy_type,
                "start_date": start_date,
                "annual_premium_eur": premium,
                "deductible_eur": int(rng.choice(DEDUCTIBLE_OPTIONS_EUR)),
            }
        )

    return pd.DataFrame(records)
