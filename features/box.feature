Feature: Box
  A box has positive dimensions, a volume and a bounding box.

  Scenario Outline: Create a valid box
    When I create a box of <length> by <width> by <height> mm
    Then its volume is <volume> mm3
    And its bounding box is <length> by <width> by <height> mm

    Examples:
      | length | width | height | volume |
      | 20     | 30    | 10     | 6000   |
      | 1      | 1     | 1      | 1      |
      | 2.5    | 4     | 3      | 30     |

  Scenario Outline: Reject an invalid box
    When I attempt to create a box of <length> by <width> by <height> mm
    Then a dimension validation error is raised

    Examples:
      | length | width | height |
      | 0      | 10    | 10     |
      | 10     | -1    | 10     |
      | 10     | 10    | 0      |
