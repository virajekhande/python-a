"""
Data Wrangler Analytics Tool
Parses, cleans, and analyzes simulated messy user records using core Python data structures.
"""

RAW_DATA = """
  Alice , bob@email.com , 24
Bob , , 30
  CHARLIE, charlie@email.com, 24
  diana , diana@spamdomain.org , 29
  eve, invalid-email, 22
  frank, FRANK@company.in , 31
"""

BANNED_DOMAINS = {"spamdomain.org", "tempmail.com", "junkmail.net"}


def is_valid_email(email: str) -> bool:
    """Basic structural check: non-empty, single '@', and a dot in the domain part."""
    if not email or email.count("@") != 1:
        return False
    local, domain = email.split("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".")


def main() -> None:
    # ---------------------------------------------------------
    # 3. TUPLES (Config, Unpacking, and Tuple Methods)
    # ---------------------------------------------------------
    print("=== 1. SYSTEM CONFIGURATION (TUPLES) ===")
    config = (100, "Guest", "v1.2", "Guest")
    max_records, default_role, version, _ = config
    role_count = config.count("Guest")
    version_idx = config.index("v1.2")

    print(f"Max Records: {max_records} | Default Role: {default_role} | Version: {version}")
    print(f"'.count(\"Guest\")': {role_count} | '.index(\"v1.2\")': {version_idx}\n")

    # ---------------------------------------------------------
    # 1. STRINGS & METHODS (Parsing and Cleaning Raw Text)
    # ---------------------------------------------------------
    print("=== 2. STRING CLEANING & PARSING ===")
    raw_lines = [line.strip() for line in RAW_DATA.strip().splitlines() if line.strip()]
    parsed_records = []

    for line in raw_lines:
        parts = [part.strip() for part in line.split(",")]
        name = parts[0].title() if len(parts) > 0 and parts[0] else "Unknown"
        email = parts[1].lower() if len(parts) > 1 and parts[1] else ""
        age_str = parts[2].strip() if len(parts) > 2 else ""
        age = int(age_str) if age_str.isdigit() else None

        parsed_records.append({"name": name, "email": email, "age": age})
        print(f"Cleaned -> Name: {name:<10} | Email: {email or '[none]':<22} | Age: {age}")

    # ---------------------------------------------------------
    # 2. LISTS, METHODS & LIST COMPREHENSIONS
    # ---------------------------------------------------------
    print("\n=== 3. LIST PROCESSING & COMPREHENSIONS ===")
    user_names = []
    for rec in parsed_records:
        user_names.append(rec["name"])  # List method #1: .append()

    user_names.sort()  # List method #2: .sort()
    print(f"Sorted cleaned names: {user_names}")

    # Demonstrating a third list method (.remove() on a copy)
    sample_names = user_names.copy()
    if "Bob" in sample_names:
        sample_names.remove("Bob")  # List method #3: .remove()
    print(f"After .remove('Bob') on copy: {sample_names}")

    valid_email_users = [
        rec["name"] for rec in parsed_records if is_valid_email(rec["email"])
    ]
    print(f"Users with valid emails (list comprehension): {valid_email_users}")

    # ---------------------------------------------------------
    # 4. SETS & SET OPERATIONS (Domains & Banned Filtering)
    # ---------------------------------------------------------
    print("\n=== 4. EMAIL DOMAINS & SET OPERATIONS ===")
    domains = {
        rec["email"].split("@")[1]
        for rec in parsed_records
        if is_valid_email(rec["email"])
    }
    flagged_domains = domains.intersection(BANNED_DOMAINS)
    allowed_domains = domains.difference(BANNED_DOMAINS)

    print(f"Unique valid domains: {sorted(domains)}")
    print(f"Banned domains found (.intersection): {sorted(flagged_domains)}")
    print(f"Allowed domains (.difference): {sorted(allowed_domains)}")

    # ---------------------------------------------------------
    # 5. DICTIONARIES, COMPREHENSIONS & SUMMARY REPORT
    # ---------------------------------------------------------
    print("\n=== 5. USER AGE MAPPING & SUMMARY REPORT ===")
    age_by_user = {
        rec["name"]: rec["age"]
        for rec in parsed_records
        if rec["age"] is not None
    }
    over_25_map = {
        name: (age > 25)
        for name, age in age_by_user.items()
    }

    print(f"{'User':<12} | {'Age':<4} | {'Over 25?':<8}")
    print("-" * 32)
    for name, age in age_by_user.items():
        status = "Yes" if over_25_map.get(name) else "No"
        print(f"{name:<12} | {age:<4} | {status:<8}")


if __name__ == "__main__":
    main()
    