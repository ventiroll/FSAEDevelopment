import unittest
import rclpy
from rclpy.executors import SingleThreadedExecutor
import time

from aer_demo_inverter.demo_inverter_node import DemoInverterNode

try:
    from aer_interfaces.msg import ControlCmd
    HAS_CUSTOM_MSG = True
except ImportError:
    HAS_CUSTOM_MSG = False
    from std_msgs.msg import Header
    class ControlCmd:
        def __init__(self):
            self.header = Header()
            self.steering_angle_rad = 0.0
            self.target_velocity_mps = 0.0
            self.target_brake_pressure_bar = 0.0
            self.emergency_stop = False


class InverterTestListener(rclpy.node.Node):
    """Subscribes to /control/command to verify published ControlCmd payloads."""
    def __init__(self):
        super().__init__('inverter_test_listener')
        self.received_messages = []
        self.sub = self.create_subscription(
            ControlCmd,
            '/control/command',
            self.callback,
            10
        )

    def callback(self, msg):
        self.received_messages.append(msg)


class TestDemoInverter(unittest.TestCase):
    """Verification Test Suite for SDSU AER Inverter Demo Node & ControlCmd Interface."""

    @classmethod
    def setUpClass(cls):
        rclpy.init()

    @classmethod
    def tearDownClass(cls):
        rclpy.shutdown()

    def setUp(self):
        self.publisher_node = DemoInverterNode()
        self.listener_node = InverterTestListener()
        self.executor = SingleThreadedExecutor()
        self.executor.add_node(self.publisher_node)
        self.executor.add_node(self.listener_node)

    def tearDown(self):
        self.publisher_node.destroy_node()
        self.listener_node.destroy_node()

    def spin_for_seconds(self, duration_sec=1.2):
        start_time = time.time()
        while (time.time() - start_time) < duration_sec:
            self.executor.spin_once(timeout_sec=0.1)

    def test_custom_interface_installed(self):
        self.assertTrue(
            HAS_CUSTOM_MSG,
            "aer_interfaces package not sourced! Run 'colcon build --merge-install' and source install/setup.bash"
        )

    def test_throttle_mode_medium_preset(self):
        self.spin_for_seconds(1.2)
        self.assertGreater(
            len(self.listener_node.received_messages), 0,
            "No messages received on /control/command topic!"
        )
        latest_msg = self.listener_node.received_messages[-1]
        self.assertAlmostEqual(
            latest_msg.target_velocity_mps, 2.5, places=2,
            msg="Default 'medium' preset should output 2.5 m/s"
        )
        self.assertFalse(
            latest_msg.emergency_stop,
            "Emergency stop flag should be False during normal operation"
        )


if __name__ == '__main__':
    unittest.main()
