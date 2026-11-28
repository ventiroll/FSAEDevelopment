FROM osrf/ros:jazzy-desktop

ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_DISTRO=jazzy
ENV ROS_DOMAIN_ID=44
ENV SETUPTOOLS_ENABLE_FEATURES=legacy-editable

# Install development, serial debugging, micro-ROS, & testing tools
RUN apt-get update && apt-get install -y     python3-colcon-common-extensions     python3-pip     python3-pytest     python3-serial     git     screen     minicom     udev     curl     && rm -rf /var/lib/apt/lists/*

# Add root to dialout and plugdev groups for OrbStack USB serial passthrough
RUN usermod -aG dialout,plugdev root || true

# Auto-source ROS 2 Jazzy and set Python 3.12 legacy-editable mode in bash profile
RUN echo "source /opt/ros/jazzy/setup.bash" >> /root/.bashrc &&     echo 'export SETUPTOOLS_ENABLE_FEATURES="legacy-editable"' >> /root/.bashrc

WORKDIR /workspace
