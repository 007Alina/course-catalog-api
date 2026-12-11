"""Inspect FastAPI routes for authentication dependencies."""

from fastapi.routing import APIRoute

from main import app


PROTECTED_DEPENDENCIES = {
    "get_current_user",
    "require_admin",
}


def collect_dependencies(dependant):
    """Collect dependency function names, including nested dependencies."""

    names = set()

    for dependency in dependant.dependencies:
        call = dependency.call

        if call is not None:
            names.add(getattr(call, "__name__", str(call)))

        names.update(collect_dependencies(dependency))

    return names


def scan_routes():
    protected = 0
    public = 0

    print("\nREST ROUTE SECURITY SCAN")
    print("=" * 75)

    for route in app.routes:
        if not isinstance(route, APIRoute):
            continue

        methods = ", ".join(sorted(route.methods - {"HEAD", "OPTIONS"}))
        dependencies = collect_dependencies(route.dependant)

        is_protected = bool(
            dependencies & PROTECTED_DEPENDENCIES
        )

        if is_protected:
            status = "PROTECTED"
            protected += 1
        else:
            status = "PUBLIC - REVIEW"
            public += 1

        print(f"{methods:10} {route.path:40} {status}")

        if dependencies:
            print(f"           Dependencies: {', '.join(sorted(dependencies))}")

    print("=" * 75)
    print(f"Protected routes: {protected}")
    print(f"Public routes to review: {public}")
    print("\nPublic routes are not automatically vulnerabilities.")
    print("Check whether each public route is intentional.")


if __name__ == "__main__":
    scan_routes()
