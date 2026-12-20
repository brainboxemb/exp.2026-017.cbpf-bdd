@native
Feature: SolidCraft geometry

  Scenario: Create a box
    Given Box(10, 10, 10)
    Then the model contains 1 closed solid
    And its dimensions are 10 by 10 by 10 mm
    And its volume is 1000 mm3

  Scenario: Create a plate with a hole
    Given Box(60, 40, 10) - Cylinder(d=8, h=20)
    Then the model contains 1 closed solid
    And its dimensions are 60 by 40 by 10 mm
    And its volume is 23497.3451754 mm3

  Scenario: Verify centered placement
    Given Box(10, 10, 10)
    Then the model contains 1 closed solid
    And its bounds are [-5, -5, -5] to [5, 5, 5]
