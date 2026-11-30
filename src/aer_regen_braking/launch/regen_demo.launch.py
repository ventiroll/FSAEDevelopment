"""
Purpose:
    Starts the regen node and simulated vehicle inputs together.

This allows regenerative-braking behavior to be tested without the STM32.
"""

from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node


def generate_launch_description():
    """Create the simulated regenerative-braking test system."""

    return LaunchDescription(
        [
            # Start the regenerative-braking ROS 2 node.
            Node(
                package="aer_regen_braking",
                executable="aer_regen_braking",
                output="screen",
            ),

            # Simulate a battery that can accept regenerated energy.
            ExecuteProcess(
                cmd=[
                    "ros2",
                    "topic",
                    "pub",
                    "-r",
                    "1",
                    "/battery_can_charge",
                    "std_msgs/msg/Bool",
                    "{data: true}",
                ],
                output="screen",
            ),

            # Simulate an available motor inverter.
            ExecuteProcess(
                cmd=[
                    "ros2",
                    "topic",
                    "pub",
                    "-r",
                    "1",
                    "/inverter_available",
                    "std_msgs/msg/Bool",
                    "{data: true}",
                ],
                output="screen",
            ),

            # Simulate a moving vehicle.
            ExecuteProcess(
                cmd=[
                    "ros2",
                    "topic",
                    "pub",
                    "-r",
                    "1",
                    "/vehicle_speed",
                    "std_msgs/msg/Float64",
                    "{data: 5.0}",
                ],
                output="screen",
            ),

            # Simulate a 50% braking request.
            ExecuteProcess(
                cmd=[
                    "ros2",
                    "topic",
                    "pub",
                    "-r",
                    "1",
                    "/brake_request",
                    "std_msgs/msg/Float64",
                    "{data: 0.5}",
                ],
                output="screen",
            ),

            # Display the approved regen result.
            ExecuteProcess(
                cmd=[
                    "ros2",
                    "topic",
                    "echo",
                    "/regen_request",
                ],
                output="screen",
            ),
            
            # Start the existing Jetson-to-STM32 bridge.
            Node(
                package="aer_bridge",
                executable="uart_bridge",
                output="screen",
                arguments=[
                    "--ros-args",
                    "--log-level",
                    "debug",
                ],
            ),
        ]
    )