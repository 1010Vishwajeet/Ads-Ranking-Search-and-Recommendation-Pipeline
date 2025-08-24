"""
java_feature_simulation.py

Simulates basic Java-like feature transformations in Python to mimic features
used in ad ranking models that originate from Java-based production systems.

Author: Vishwajeet Kulkarni
"""

import numpy as np
import pandas as pd


def java_hash_feature(string_input: str, num_buckets: int = 1000) -> int:
    """
    Mimics Java's hashCode() behavior and applies modular bucketing.

    Args:
        string_input (str): Input string feature.
        num_buckets (int): Number of buckets for hashing.

    Returns:
        int: Bucketed hash code.
    """
    hash_code = 0
    for char in string_input:
        hash_code = (31 * hash_code + ord(char)) & 0xFFFFFFFF
    return hash_code % num_buckets


def simulate_java_feature_vector(df: pd.DataFrame, feature_columns: list) -> pd.DataFrame:
    """
    Simulate Java-style feature hashing on selected string columns.

    Args:
        df (pd.DataFrame): Input DataFrame.
        feature_columns (list): List of column names to transform.

    Returns:
        pd.DataFrame: Transformed DataFrame with hashed features.
    """
    for col in feature_columns:
        new_col = f"{col}_java_hash"
        df[new_col] = df[col].astype(str).apply(lambda x: java_hash_feature(x))
    return df


if __name__ == "__main__":
    # Example usage
    sample_df = pd.DataFrame({
        'ad_category': ['auto', 'finance', 'retail', 'tech'],
        'user_segment': ['A', 'B', 'C', 'D']
    })

    print("Original DataFrame:")
    print(sample_df)

    transformed_df = simulate_java_feature_vector(sample_df, ['ad_category', 'user_segment'])

    print("\nTransformed DataFrame with Java-style hashed features:")
    print(transformed_df)
