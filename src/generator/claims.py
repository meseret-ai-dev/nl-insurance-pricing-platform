"""Generate synthetic Dutch insurance claim records."""

from datetime import timedelta

import numpy as np
import pandas as pd

CLAIM_STATUSES = ["approved", "pending", "rejected"]
CLAIM_STATUS_PROBS = [0.75, 0.15, 0.10]

CLAIM_COLUMNS = [
    "claim_id",
    "policy_id",
    "claim_date",
    "claim_amount_eur",
    "status",
]


def generate_claims(
    policies_df: pd.DataFrame,
    claim_rate: float = 0.25,
    seed: int = 42,
) -> pd.DataFrame:
    """Create a DataFrame of claims linked to existing policies.

    Args:
        policies_df: DataFrame with 'policy_id' and 'start_date' columns.
        claim_rate: Average number of claims per policy (Poisson lambda).
        seed: Random seed for reproducibility.

    Returns:
        DataFrame with one row per claim.
    """
    rng = np.random.default_rng(seed)

    records = []
    claim_counter = 1

    for row in policies_df.itertuples(index=False):
        n_claims = int(rng.poisson(lam=claim_rate))
        for _ in range(n_claims):
            days_after_start = int(rng.integers(1, 365))
            claim_date = row.start_date + timedelta(days=days_after_start)
            amount = round(float(rng.lognormal(mean=6.5, sigma=0.9)), 2)

            records.append(
                {
                    "claim_id": f"CLM-{claim_counter:06d}",
                    "policy_id": row.policy_id,
                    "claim_date": claim_date,
                    "claim_amount_eur": amount,
                    "status": str(rng.choice(CLAIM_STATUSES, p=CLAIM_STATUS_PROBS)),
                }
            )
            claim_counter += 1

    return pd.DataFrame(records, columns=CLAIM_COLUMNS)
