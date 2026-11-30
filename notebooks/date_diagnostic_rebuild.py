# ============================================================
# COMPLETE DATE DIAGNOSTIC + INTERVAL REBUILD
# ============================================================

print("=" * 60)
print("1. ORIGINAL DATASET")
print("=" * 60)

print("Dataset shape:", df.shape)
print("Decision date dtype:", df["decision_date"].dtype)
print("Registration date dtype:", df["registration_date_clean"].dtype)

print("\nDecision date samples:")
display(df["decision_date"].head(10))

print("\nRegistration date samples:")
display(df["registration_date_clean"].head(10))

print("\nMissing dates BEFORE conversion:")
print("Decision dates:", df["decision_date"].isna().sum())
print("Registration dates:", df["registration_date_clean"].isna().sum())


# ============================================================
# 2. DATE CONVERSION
# ============================================================

df["decision_date"] = pd.to_datetime(
    df["decision_date"],
    errors="coerce"
)

df["registration_date_clean"] = pd.to_datetime(
    df["registration_date_clean"],
    errors="coerce"
)

print("\nMissing dates AFTER conversion:")
print("Decision dates:", df["decision_date"].isna().sum())
print("Registration dates:", df["registration_date_clean"].isna().sum())


# ============================================================
# 3. CREATE REGISTRATION-TO-DECISION INTERVAL
# ============================================================

df["registration_interval_days"] = (
    df["decision_date"] - df["registration_date_clean"]
).dt.days

print("\nInterval samples:")
display(
    df[[
        "registration_date_clean",
        "decision_date",
        "registration_interval_days"
    ]].head(10)
)


# ============================================================
# 4. IDENTIFY INVALID RECORDS
# ============================================================

placeholder_mask = (
    df["registration_date_clean"] == pd.Timestamp("1970-01-01")
)

negative_interval_mask = (
    df["registration_interval_days"] < 0
)

missing_interval_mask = (
    df["registration_interval_days"].isna()
)

print("\nInvalid record counts:")
print("Placeholder dates:", placeholder_mask.sum())
print("Negative intervals:", negative_interval_mask.sum())
print("Missing intervals:", missing_interval_mask.sum())


# ============================================================
# 5. BUILD VALID INTERVAL DATASET
# ============================================================

valid_interval_mask = (
    df["registration_interval_days"].notna()
    & ~placeholder_mask
    & ~negative_interval_mask
)

interval_df = df.loc[valid_interval_mask].copy()

print("\nValid interval dataset:")
print("Original records:", len(df))
print("Valid records:", len(interval_df))
print("Excluded records:", len(df) - len(interval_df))


# ============================================================
# 6. CHECK VALID INTERVALS
# ============================================================

print("\nInterval validation:")
print("Missing:", interval_df["registration_interval_days"].isna().sum())
print("Negative:", (interval_df["registration_interval_days"] < 0).sum())
print("Minimum:", interval_df["registration_interval_days"].min())
print("Maximum:", interval_df["registration_interval_days"].max())


# ============================================================
# 7. DESCRIPTIVE STATISTICS
# ============================================================

interval_stats = pd.DataFrame({
    "Statistic": [
        "Mean",
        "Median",
        "Standard deviation",
        "Minimum",
        "Maximum",
        "Q1",
        "Q3",
        "IQR",
        "Skewness"
    ],
    "Value": [
        interval_df["registration_interval_days"].mean(),
        interval_df["registration_interval_days"].median(),
        interval_df["registration_interval_days"].std(),
        interval_df["registration_interval_days"].min(),
        interval_df["registration_interval_days"].max(),
        interval_df["registration_interval_days"].quantile(0.25),
        interval_df["registration_interval_days"].quantile(0.75),
        (
            interval_df["registration_interval_days"].quantile(0.75)
            - interval_df["registration_interval_days"].quantile(0.25)
        ),
        interval_df["registration_interval_days"].skew()
    ]
})

print("\nDescriptive statistics:")
display(interval_stats)


# ============================================================
# 8. SAVE OUTPUT
# ============================================================

interval_stats.to_csv(
    TABLES_DIR / "interval_summary_statistics.csv",
    index=False
)

interval_df.to_csv(
    TABLES_DIR / "valid_registration_intervals.csv",
    index=False
)

print("\nSaved:")
print("interval_summary_statistics.csv")
print("valid_registration_intervals.csv")
print("\nDIAGNOSTIC AND REBUILD COMPLETE.")