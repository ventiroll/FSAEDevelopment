# SDSU Aztec Electric Racing (AER) — Inverter Demo Workspace

## Overview

This standalone workspace contains the **ROS 2 Jazzy** inverter demo node (`aer_demo_inverter`), the custom `aer_interfaces` package (`ControlCmd`), automated integration tests, and C++ micro-ROS firmware for the **STM32 NUCLEO-G474RE**.

It supports two workflows:
- **Local Development & Testing:** Optimized for **OrbStack** on macOS (Apple Silicon & Intel) and standard Linux Dev Containers.
- **Hardware-in-the-Loop (HIL) Demo:** Native **Ubuntu 24.04** / **Jetson Orin** communicating with the STM32 over USB serial.

### Related Repositories
- **Jetson / Main Workspace:** [ventiroll/FSAEDevelopment](https://github.com/ventiroll/FSAEDevelopment) (use the `inverterdemo` branch)
- **Microcontroller Firmware:** [Bazzarro/AER-AUTON-Microcontroller](https://github.com/Bazzarro/AER-AUTON-Microcontroller)

---

## Prerequisites & Hardware Requirements

- **Host OS:** Ubuntu 24.04 (native) or macOS/Linux with Docker/OrbStack for containerized dev.
- **Target Platform:** NVIDIA Jetson Orin (strongly recommended for real-time operation).
- **Microcontroller:** STM32 NUCLEO-G474RE.
- **Tools & Cables:** USB to micro-USB data cable, and a multimeter to verify pin outputs.

---

## Setup

### Option A: Local Dev Container (OrbStack / VS Code)

1. Open this directory in **VS Code**.
2. Ensure **OrbStack** (macOS) or Docker (Linux) is running.
3. Click **Reopen in Container** when prompted by VS Code.
4. VS Code will build the ARM64 container and automatically run `colcon build`.

### Option B: Native Ubuntu 24.04 / Jetson Orin

1. Complete the initial installation steps in both the Jetson and Microcontroller repositories.
2. Switch to the `inverterdemo` branch in the Jetson repository:
   ```bash
   cd ~/FSAEDevelopment
   git checkout inverterdemo
