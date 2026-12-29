"""Run all synthetic data generators and save outputs as Parquet."""

from pathlib import Path

from generator.claims import generate_claims
from generator.customers import generate_customers
from generator.policies import generate_policies


def generate_all(
    output_dir: Path = Path("data/raw"),
    n_customers: int = 1_000,
    n_policies: int = 1_500,
    claim_rate: float = 0.25,
    seed: int = 42,
) -> dict[str, Path]:
    """Generate customers, policies, and claims and write them to Parquet.

    Args:
        output_dir: Folder where Parquet files will be written.
        n_customers: Number of customers to generate.
        n_policies: Number of policies to generate.
        claim_rate: Average claims per policy.
        seed: Random seed for reproducibility.

    Returns:
        Dictionary mapping table names to their written Parquet file paths.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    customers_df = generate_customers(n_customers=n_customers, seed=seed)
    policies_df = generate_policies(
        customers_df,
        n_policies=n_policies,
        seed=seed,
    )
    claims_df = generate_claims(
        policies_df,
        claim_rate=claim_rate,
        seed=seed,
    )

    tables = {
        "customers": customers_df,
        "policies": policies_df,
        "claims": claims_df,
    }

    written_paths: dict[str, Path] = {}
    for name, df in tables.items():
        file_path = output_dir / f"{name}.parquet"
        df.to_parquet(file_path, index=False)
        written_paths[name] = file_path
        print(f"Wrote {len(df):,} rows -> {file_path}")

    return written_paths


if __name__ == "__main__":
    generate_all()
