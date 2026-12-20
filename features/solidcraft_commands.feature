@stub
Feature: SolidCraft command generation

  @SPEC_BOX @CASE_BOX_STUB_CREATE @example
  Scenario: Create a box
    Given Box(10, 10, 10)
    Then CBPF generates solid.box(10, 10, 10)

  @SPEC_CYLINDER @CASE_CYLINDER_STUB_CREATE @example
  Scenario: Create a cylinder
    Given Cylinder(d=8, h=20)
    Then CBPF generates solid.cylinder(8, 20)

  @SPEC_CUT @CASE_CUT_STUB_CENTER @example
  Scenario: Create a plate with a hole
    Given Box(60, 40, 10) - Cylinder(d=8, h=20)
    Then CBPF generates solid.box(60, 40, 10)
    And then solid.cylinder(8, 20, operation="cut", targets=["FixtureBody"])

  @SPEC_CUT @CASE_CUT_STUB_OFFSET
  Scenario: Create a plate with an offset hole
    Given Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15)
    Then CBPF generates solid.box(60, 40, 10)
    And then solid.cylinder(8, 20, operation="cut", base=[15, 0, -10])

  @SPEC_BOX @CASE_BOX_STUB_DEFAULTS
  Scenario: Verify centered box placement and defaults
    Given Box(10, 10, 10)
    Then CBPF generates solid.box(10, 10, 10, operation="new", corner=[-5, -5, -5], body_name="Box")

  @SPEC_BOX @CASE_BOX_STUB_DIMENSIONS
  Scenario Outline: Create a box with different dimensions
    Given Box(<x>, <y>, <z>)
    Then CBPF generates solid.box(<x>, <y>, <z>)

    Examples:
      | x  | y  | z  |
      | 60 | 40 | 10 |
      | 20 | 30 | 40 |
      | 15 | 25 | 35 |

  @SPEC_BOX @CASE_BOX_STUB_INVALID
  Scenario: Reject an invalid box
    Given Box(10, -5, 10)
    Then CBPF raises a validation error
