"""
Purpose:
    Tests the regenerative-braking safety logic without vehicle hardware.

These tests verify that unsafe conditions always produce zero regen.
"""
import unittest

from aer_regen_braking.regen_logic import calculate_regen_request


class TestRegenLogic(unittest.TestCase):
    """Tests normal and unsafe regenerative-braking conditions."""

    def test_normal_regen_request_is_allowed(self):
        """A valid request should be accepted."""
        decision = calculate_regen_request(
            brake_request=0.5,
            emergency_active=False,
            battery_can_charge=True,
            inverter_available=True,
            vehicle_speed_mps=5.0,
        )

        self.assertEqual(decision.request, 0.5)
        self.assertTrue(decision.enabled)
        self.assertEqual(decision.reason, "regen_allowed")

    def test_emergency_disables_regen(self):
        """Emergency braking conditions must disable regen."""
        decision = calculate_regen_request(
            brake_request=0.8,
            emergency_active=True,
            battery_can_charge=True,
            inverter_available=True,
            vehicle_speed_mps=5.0,
        )

        self.assertEqual(decision.request, 0.0)
        self.assertFalse(decision.enabled)
        self.assertEqual(decision.reason, "emergency_active")

    def test_battery_unable_to_charge_disables_regen(self):
        """Regen must stop if the battery cannot accept energy."""
        decision = calculate_regen_request(
            brake_request=0.8,
            emergency_active=False,
            battery_can_charge=False,
            inverter_available=True,
            vehicle_speed_mps=5.0,
        )

        self.assertEqual(decision.request, 0.0)
        self.assertFalse(decision.enabled)

    def test_inverter_unavailable_disables_regen(self):
        """Regen must stop if the inverter is unavailable."""
        decision = calculate_regen_request(
            brake_request=0.8,
            emergency_active=False,
            battery_can_charge=True,
            inverter_available=False,
            vehicle_speed_mps=5.0,
        )

        self.assertEqual(decision.request, 0.0)
        self.assertFalse(decision.enabled)

    def test_request_is_limited_to_maximum(self):
        """Requests above the maximum must be clamped."""
        decision = calculate_regen_request(
            brake_request=1.5,
            emergency_active=False,
            battery_can_charge=True,
            inverter_available=True,
            vehicle_speed_mps=5.0,
            max_regen_request=1.0,
        )

        self.assertEqual(decision.request, 1.0)
        self.assertTrue(decision.enabled)


if __name__ == "__main__":
    unittest.main()