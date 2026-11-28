#!/usr/bin/env bash
set -e

echo "=================================================="
echo " SDSU AER - OrbStack Test Launcher & Health Check"
echo "=================================================="

export SETUPTOOLS_ENABLE_FEATURES="legacy-editable"

if [ -z "" ]; then
    echo "[1/4] Sourcing ROS 2 Jazzy..."
    source /opt/ros/jazzy/setup.bash
else
    echo "[1/4] ROS 2 () environment active."
fi

if [ -f "install/setup.bash" ]; then
    echo "[2/4] Sourcing workspace overlay..."
    source install/setup.bash
else
    echo "[2/4] Workspace build not found. Building workspace now..."
    colcon build --symlink-install --merge-install
    source install/setup.bash
fi

echo "[3/4] Verifying rclpy Python module..."
python3 -c "import rclpy; print('      rclpy successfully loaded!')"

echo "[4/4] Executing unit tests..."
echo "--------------------------------------------------"
pytest src/aer_demo_inverter/test/test_demo_inverter.py -v
