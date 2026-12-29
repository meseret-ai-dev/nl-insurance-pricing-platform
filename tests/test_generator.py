"""Data quality tests for the synthetic Dutch insurance generator."""

from pathlib import Path

import pandas as pd

from generator.claims import generate_claims
from generator.customers import generate_customers
from generator.policies import generate_policies
from generator.run import generate_all


def test_customers_schema_and_uniqueness() -> None:
    df = generate_customers(n_customers=50, seed=42)

    assert len(df) == 50
    assert list(df.columns) == [
        "customer_id",
        "full_name",
        "birth_date",
        "postal_code",
        "city",
    ]
    assert df["customer_id"].is_unique
    assert not df.isna().any().any()


def test_customers_are_reproducible() -> None:
    df1 = generate_customers(n_customers=20, seed=99)
    df2 = generate_customers(n_customers=20, seed=99)

    pd.testing.assert_frame_equal(df1, df2)


def test_policies_link_to_valid_customers() -> None:
    customers = generate_customers(n_customers=30, seed=42)
    policies = generate_policies(customers, n_policies=60, seed=42)

    assert len(policies) == 60
    assert policies["policy_id"].is_unique
    assert set(policies["customer_id"]).issubset(set(customers["customer_id"]))
    assert (policies["annual_premium_eur"] > 0).all()


def test_claims_link_to_valid_policies_and_dates() -> None:
    customers = generate_customers(n_customers=50, seed=42)
    policies = generate_policies(customers, n_policies=100, seed=42)
    claims = generate_claims(policies, claim_rate=0.5, seed=42)

    assert len(claims) > 0
    assert claims["claim_id"].is_unique
    assert set(claims["policy_id"]).issubset(set(policies["policy_id"]))
    assert (claims["claim_amount_eur"] > 0).all()

    merged = claims.merge(policies, on="policy_id", how="left")
    assert (merged["claim_date"] > merged["start_date"]).all()


def test_generate_all_writes_readable_parquet(tmp_path: Path) -> None:
    paths = generate_all(
        output_dir=tmp_path,
        n_customers=20,
        n_policies=30,
        seed=42,
    )

    assert set(paths.keys()) == {"customers", "policies", "claims"}
    for path in paths.values():
        assert path.exists()

    customers_back = pd.read_parquet(paths["customers"])
    policies_back = pd.read_parquet(paths["policies"])
    assert len(customers_back) == 20
    assert len(policies_back) == 30
