"""Generate synthetic Dutch insurance customer records."""

import pandas as pd
from faker import Faker


def generate_customers(n_customers: int = 100, seed: int = 42) -> pd.DataFrame:
    """Create a DataFrame of synthetic Dutch customers.

    Args:
        n_customers: Number of customers to generate.
        seed: Random seed so results are reproducible.

    Returns:
        DataFrame with one row per customer.
    """
    fake = Faker("nl_NL")
    Faker.seed(seed)

    records = []
    for i in range(1, n_customers + 1):
        records.append(
            {
                "customer_id": f"CUST-{i:06d}",
                "full_name": fake.name(),
                "birth_date": fake.date_of_birth(minimum_age=18, maximum_age=85),
                "postal_code": fake.postcode(),
                "city": fake.city(),
            }
        )

    return pd.DataFrame(records)
