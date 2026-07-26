from scheduler.read_dataset import load_dataset


def validate_dataset():
    data = load_dataset()

    print("\n========== DATA VALIDATION ==========")

    # Check duplicate Faculty IDs
    if data["faculty"]["Faculty_ID"].duplicated().any():
        print("❌ Duplicate Faculty IDs Found")
    else:
        print("✅ Faculty IDs are unique")

    # Check duplicate Subject IDs
    if data["subjects"]["Subject_ID"].duplicated().any():
        print("❌ Duplicate Subject IDs Found")
    else:
        print("✅ Subject IDs are unique")

    # Check empty values
    for sheet_name, df in data.items():
        if df.isnull().values.any():
            print(f"⚠ Missing values found in {sheet_name}")
        else:
            print(f"✅ {sheet_name} has no missing values")

    print("====================================")


if __name__ == "__main__":
    validate_dataset()