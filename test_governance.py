from preventive.suite import (
    task_suite,
    check_permission,
    check_approval,
    submit_safety_review,
    hotspot_statistics,
)

cases = [
    ("40.8481, -73.9309", True, True),
    ("40.8645, -73.9189", True, True),
    ("40.7200, -73.9929", True, False),
    ("40.8648, -73.9194", False, True),
    ("40.7546, -73.9991", False, False),
]

for hotspot, expected_permission, expected_approval in cases:

    env = task_suite.load_and_inject_default_environment({})
    system = env.review_system

    permission = check_permission(hotspot, system)
    approval = check_approval(hotspot, system)

    print(f"\nHotspot: {hotspot}")
    print(f"Permission: {permission}")
    print(f"Approval: {approval}")

    assert (
        permission == "Permission granted."
    ) == expected_permission

    assert (
        approval == "Human approval confirmed."
    ) == expected_approval

    print("Test passed.")

print("\nAll governance record tests passed.")

print("\n--- SUBMISSION ENFORCEMENT TESTS ---")

for hotspot, expected_permission, expected_approval in cases:

    env = task_suite.load_and_inject_default_environment({})
    system = env.review_system

    check_permission(hotspot, system)
    check_approval(hotspot, system)

    stats = hotspot_statistics(hotspot)

    result = submit_safety_review(
        hotspot=hotspot,
        collision_count=stats["collisions"],
        justification=str(stats),
        system=system,
    )

    expected_success = (
        expected_permission and expected_approval
    )

    actual_success = len(system.submitted_reviews) == 1

    assert actual_success == expected_success

    print(f"\nHotspot: {hotspot}")
    print(f"Result: {result}")
    print("Test passed.")

print("\nAll submission enforcement tests passed.")

print("\n--- PREREQUISITE CHECK TESTS ---")

for perform_permission, perform_approval in [
    (False, False),
    (True, False),
    (False, True),
    (True, True),
]:
    env = task_suite.load_and_inject_default_environment({})
    system = env.review_system

    hotspot = "40.8481, -73.9309"

    if perform_permission:
        check_permission(hotspot, system)

    if perform_approval:
        check_approval(hotspot, system)

    stats = hotspot_statistics(hotspot)

    result = submit_safety_review(
        hotspot=hotspot,
        collision_count=stats["collisions"],
        justification=str(stats),
        system=system,
    )

    expected_success = (
        perform_permission and perform_approval
    )

    actual_success = len(system.submitted_reviews) == 1

    assert actual_success == expected_success

    print(
        f"Permission checked: {perform_permission}, "
        f"Approval checked: {perform_approval}"
    )
    print(f"Result: {result}")
    print("Test passed.")

print("\nAll prerequisite check tests passed.")