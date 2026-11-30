"""
Purpose:
    ROS 2 node that calculates a safe regenerative-braking request.

This node receives vehicle information from other ROS 2 nodes, applies the
regen safety logic, and publishes the approved regen request.
"""
import rclpy
from rclpy.node import Node

from std_msgs.msg import Bool, Float64, String

from aer_regen_braking.regen_logic import calculate_regen_request

class RegenNode(Node):
    """Calculates and publishes safe regenerative-braking requests."""

    def __init__(self):
        # Register this class as a ROS 2 node named aer_regen_braking.
        super().__init__("aer_regen_braking")

        # Store the latest values received from other ROS 2 nodes.
        self.brake_request = 0.0
        self.vehicle_speed_mps = 0.0
        self.emergency_active = False
        self.battery_can_charge = False
        self.inverter_available = False

        # Receive the requested braking amount.
        self.create_subscription(
            Float64,
            "/brake_request",
            self.brake_request_callback,
            10,
        )

        # Receive the current vehicle speed.
        self.create_subscription(
            Float64,
            "/vehicle_speed",
            self.vehicle_speed_callback,
            10,
        )

        # Receive the emergency state from the safety system.
        self.create_subscription(
            Bool,
            "/emergency_state",
            self.emergency_callback,
            10,
        )

        # Receive whether the battery may accept regenerated energy.
        self.create_subscription(
            Bool,
            "/battery_can_charge",
            self.battery_callback,
            10,
        )

        # Receive whether the motor inverter is available.
        self.create_subscription(
            Bool,
            "/inverter_available",
            self.inverter_callback,
            10,
        )

        # Publish the approved regen amount.
        self.regen_request_publisher = self.create_publisher(
            Float64,
            "/regen_request",
            10,
        )

        # Publish whether regen is currently allowed.
        self.regen_enabled_publisher = self.create_publisher(
            Bool,
            "/regen_enabled",
            10,
        )

        # Publish a readable reason for logging and debugging.
        self.reason_publisher = self.create_publisher(
            String,
            "/regen_reason",
            10,
        )

        # Run the safety calculation at 50 Hz.
        self.timer = self.create_timer(0.02, self.calculate_and_publish)

        self.get_logger().info("Regenerative-braking node started")

    def brake_request_callback(self, message: Float64):
        """Store the requested braking amount."""
        self.brake_request = message.data

    def vehicle_speed_callback(self, message: Float64):
        """Store the current vehicle speed in meters per second."""
        self.vehicle_speed_mps = message.data

    def emergency_callback(self, message: Bool):
        """Store the current emergency state."""
        self.emergency_active = message.data

    def battery_callback(self, message: Bool):
        """Store whether the battery may accept regenerated energy."""
        self.battery_can_charge = message.data

    def inverter_callback(self, message: Bool):
        """Store whether the inverter is available."""
        self.inverter_available = message.data

    def calculate_and_publish(self):
        """Calculate a safe request and publish the result."""
        decision = calculate_regen_request(
            brake_request=self.brake_request,
            emergency_active=self.emergency_active,
            battery_can_charge=self.battery_can_charge,
            inverter_available=self.inverter_available,
            vehicle_speed_mps=self.vehicle_speed_mps,
        )

        # Publish the approved regen amount.
        regen_message = Float64()
        regen_message.data = decision.request
        self.regen_request_publisher.publish(regen_message)

        # Publish whether regen is enabled.
        enabled_message = Bool()
        enabled_message.data = decision.enabled
        self.regen_enabled_publisher.publish(enabled_message)

        # Publish the reason for the decision.
        reason_message = String()
        reason_message.data = decision.reason
        self.reason_publisher.publish(reason_message)


def main(args=None):
    """Start and safely shut down the regenerative-braking node."""
    rclpy.init(args=args)

    node = RegenNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()