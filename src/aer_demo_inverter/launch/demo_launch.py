import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = get_package_share_directory('aer_demo_inverter')
    param_file = os.path.join(pkg_share, 'config', 'demo_params.yaml')

    throttle_arg = DeclareLaunchArgument(
        'throttle_mode',
        default_value='medium',
        description='Throttle preset mode: slow (1.0m/s), medium (2.5m/s), hard (5.0m/s)'
    )

    return LaunchDescription([
        throttle_arg,
        Node(
            package='aer_demo_inverter',
            executable='demo_inverter_node',
            name='demo_inverter_node',
            parameters=[
                param_file,
                {'throttle_mode': LaunchConfiguration('throttle_mode')}
            ],
            output='screen'
        )
    ])
