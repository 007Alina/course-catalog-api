"""Inspect GraphQL queries, mutations, and field-level permissions."""

from graphql_api import schema


def get_permissions(field):
    """Read permission classes from Strawberry field extensions."""

    permissions = []

    for extension in getattr(field, "extensions", []):
        permission_classes = getattr(
            extension, "permission_classes", []
        )

        for permission in permission_classes:
            permissions.append(
                getattr(permission, "__name__", str(permission))
            )

    return permissions


def scan_graphql():
    protected = 0
    public = 0

    print("\nGRAPHQL SECURITY SCAN")
    print("=" * 75)

    for type_name in ("Query", "Mutation"):
        root = schema.get_type_by_name(type_name)

        if root is None:
            continue

        print(f"\n{type_name.upper()}")

        for field in root.fields:
            permissions = get_permissions(field)

            if permissions:
                status = "PROTECTED"
                protected += 1
            else:
                status = "PUBLIC - REVIEW"
                public += 1

            print(f"{field.name:25} {status}")

            if permissions:
                print(f"                          Permissions: {', '.join(permissions)}")

    print("\nFIELD-LEVEL PERMISSIONS")
    print("-" * 75)

    for type_name in ("Course", "Student", "Enrollment", "User"):
        graphql_type = schema.get_type_by_name(type_name)

        if graphql_type is None:
            continue

        for field in graphql_type.fields:
            permissions = get_permissions(field)

            if permissions:
                print(
                    f"{type_name}.{field.name}: "
                    f"{', '.join(permissions)}"
                )

    print("\n" + "=" * 75)
    print(f"Protected root operations: {protected}")
    print(f"Public root operations to review: {public}")
    print("Field-level permissions are listed separately.")
    print("Public operations are not automatically vulnerabilities.")


if __name__ == "__main__":
    scan_graphql()
