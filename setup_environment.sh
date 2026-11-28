#!/bin/bash
set -e
echo "=================================================="
echo "  Setting up SDSU AER Inverter Demo Workspace (OrbStack)"
echo "=================================================="

export SETUPTOOLS_ENABLE_FEATURES="legacy-editable"

if [ -f "/opt/ros/jazzy/setup.bash" ]; then
    source /opt/ros/jazzy/setup.bash
fi

rm -rf build/ install/ log/

colcon build --symlink-install --merge-install

if [ -f "install/setup.bash" ]; then
    source install/setup.bash
fi

echo "=================================================="
echo "Workspace build complete!"
echo "To launch the demo node:"
echo "  ros2 launch aer_demo_inverter demo_launch.py throttle_mode:=medium"
echo "To run automated tests:"
echo "  bash run_tests.sh"
echo "=================================================="
