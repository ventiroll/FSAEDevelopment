import unittest

from aer_bridge.uart_protocol import UartCommandBuilder


class TestUartCommandBuilder(unittest.TestCase):
    """Tests normal and emergency UART commands."""

    def setUp(self):
        self.builder = UartCommandBuilder()

    def test_normal_command_contains_controls(self):
        payload = self.builder.build_payload(
            speed_meters_per_second=3.0,
            steering_radians=0.05,
            regen_request=0.5,
            regen_enabled=True,
            emergency_state=False,
        )

        self.assertEqual(
            payload,
            "CMD,SPEED=3.00,STEER=0.050,"
            "REGEN=0.500,REGEN_ENABLE=1,EMERGENCY=0\n",
        )

    def test_emergency_disables_regeneration(self):
        payload = self.builder.build_payload(
            speed_meters_per_second=3.0,
            steering_radians=0.05,
            regen_request=0.5,
            regen_enabled=True,
            emergency_state=True,
        )

        self.assertIn("REGEN=0.000", payload)
        self.assertIn("REGEN_ENABLE=0", payload)
        self.assertIn("EMERGENCY=1", payload)

    def test_emergency_overrides_regen_request(self):
        payload = self.builder.build_payload(
            speed_meters_per_second=5.0,
            steering_radians=0.4,
            regen_request=1.0,
            regen_enabled=True,
            emergency_state=True,
        )

        self.assertIn("REGEN=0.000", payload)
        self.assertIn("REGEN_ENABLE=0", payload)
        self.assertIn("EMERGENCY=1", payload)

    def test_emergency_preserves_current_speed_and_steering(self):
        payload = self.builder.build_payload(
            speed_meters_per_second=2.0,
            steering_radians=0.4,
            regen_request=0.5,
            regen_enabled=True,
            emergency_state=True,
        )

        self.assertIn("SPEED=2.00", payload)
        self.assertIn("STEER=0.400", payload)

    def test_normal_command_does_not_request_emergency(self):
        payload = self.builder.build_payload(
            speed_meters_per_second=2.0,
            steering_radians=-0.1,
            regen_request=0.0,
            regen_enabled=False,
            emergency_state=False,
        )

        self.assertIn("EMERGENCY=0", payload)
        self.assertIn("REGEN_ENABLE=0", payload)


if __name__ == "__main__":
    unittest.main()