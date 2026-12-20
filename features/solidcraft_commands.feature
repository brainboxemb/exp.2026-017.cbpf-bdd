Feature: SolidCraft command generation
  CBPF translates Python CAD models into the expected native commands
  without starting the SolidCraft engine.

  Scenario: Create a centered 10 mm cube
    Given the CBPF model
      """
      from cbpf import Box

      model = Box(10, 10, 10)
      """
    When the model is translated to SolidCraft commands
    Then the complete SolidCraft command sequence is
      """
      [
        {
          "command": "solid.box",
          "params": {
            "length": 10,
            "width": 10,
            "height": 10,
            "operation": "new",
            "corner": [-5, -5, -5],
            "body_name": "Box"
          }
        }
      ]
      """
