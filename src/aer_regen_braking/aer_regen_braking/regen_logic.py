"""
Purpose:
    Decide whether regenerative braking is safe to use.

This file does not communicate with the STM32 or motor inverter.
It only validates and limits the requested regenerative-braking amount.
"""
from dataclasses import dataclass
import math


@dataclass
class RegenDecision:
    """
    Stores the result of the regen safety decision.

    request:
        Approved regen request between 0.0 and 1.0.

    enabled:
        True if regen is allowed.

    reason:
        Explanation for the decision.
    """

    request: float
    enabled: bool
    reason: str


def calculate_regen_request(
    brake_request: float,
    emergency_active: bool,
    battery_can_charge: bool,
    inverter_available: bool,
    vehicle_speed_mps: float,
    max_regen_request: float = 1.0,
    minimum_speed_mps: float = 0.1,
) -> RegenDecision:
    """
    Check whether regenerative braking can safely be used.

    The function returns zero regen whenever a safety condition fails.
    """

    # Emergency conditions always disable regenerative braking.
    if emergency_active:
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="emergency_active",
        )

    # Collect numeric inputs so they can all be checked together.
    numeric_values = (
        brake_request,
        vehicle_speed_mps,
        max_regen_request,
        minimum_speed_mps,
    )

    # Reject NaN or infinite values because they are unsafe to use.
    if not all(math.isfinite(value) for value in numeric_values):
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="invalid_numeric_input",
        )

    # Regen is not allowed if the battery cannot accept more energy.
    if not battery_can_charge:
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="battery_cannot_charge",
        )

    # Regen is not allowed if the inverter is unavailable.
    if not inverter_available:
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="inverter_unavailable",
        )

    # Regen is ineffective and unnecessary when the vehicle is stopped.
    if vehicle_speed_mps < minimum_speed_mps:
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="vehicle_speed_too_low",
        )

    # A negative maximum would be an invalid configuration.
    if max_regen_request < 0.0:
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="invalid_maximum",
        )

    # Prevent negative braking requests.
    safe_request = max(brake_request, 0.0)

    # Prevent the request from exceeding the configured maximum.
    safe_request = min(safe_request, max_regen_request)

    # A zero request is valid, but regen is not actively enabled.
    if safe_request == 0.0:
        return RegenDecision(
            request=0.0,
            enabled=False,
            reason="no_braking_requested",
        )

    # All safety checks passed, so approve the limited request.
    return RegenDecision(
        request=safe_request,
        enabled=True,
        reason="regen_allowed",
    )