"""
Purpose:
    Builds the provisional command sent from the Jetson to the STM32.

The protocol format is temporary until the team confirms the final
STM32 and CM200 interface.
"""


class UartCommandBuilder:
    """Creates validated command messages for the STM32."""

    def build_payload(
        self,
        speed_meters_per_second: float,
        steering_radians: float,
        regen_request: float,
        regen_enabled: bool,
        emergency_state: bool,
    ) -> str:
        """
        Build one newline-terminated command for the STM32.

        Regen request is currently normalized:
            0.0 = no regenerative braking
            1.0 = maximum allowed regenerative braking
        """

        # Emergency state always overrides the normal regen request.
        if emergency_state:
            regen_request = 0.0
            regen_enabled = False

        # Keep the regen request within the safe normalized range.
        regen_request = max(0.0, min(regen_request, 1.0))

        # Convert the Boolean enable value into a simple protocol value.
        regen_enable_value = int(regen_enabled)

        # Build a readable, newline-terminated message.
        return (
            "CMD,"
            f"SPEED={speed_meters_per_second:.2f},"
            f"STEER={steering_radians:.3f},"
            f"REGEN={regen_request:.3f},"
            f"REGEN_ENABLE={regen_enable_value},"
            f"EMERGENCY={int(emergency_state)}\n"
        )