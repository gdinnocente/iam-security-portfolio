"""Demonstrate an offline access review using fictional role permissions."""

def review_access(current: set[str], approved: set[str]) -> dict[str, set[str]]:
    return {
        "retain": current & approved,
        "add_after_approval": approved - current,
        "review_for_removal": current - approved,
    }


def main() -> None:
    current = {"Email", "Sales", "CRM"}
    approved = {"Email", "Accounting"}
    result = review_access(current, approved)
    print("Role change: Sales -> Accounting")
    for action, permissions in result.items():
        print(f"{action.replace('_', ' ').title()}: {', '.join(sorted(permissions)) or 'None'}")

    print("\nAccess control matrix (1 = granted, 0 = not granted)")
    print(f"{'Permission':<16} {'Current':<10} {'Approved':<10}")
    for permission in sorted(current | approved):
        print(f"{permission:<16} {int(permission in current):<10} {int(permission in approved):<10}")


if __name__ == "__main__":
    main()
