# UAV–UGV Collaborative Digital Twin

<p align="center">



https://github.com/user-attachments/assets/3fd7706f-54cf-4ff5-bfa9-61ab9b556e4f



</p>

<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-Lyrical_Luth-22314E?style=flat-square&logo=ros&logoColor=white" alt="ROS 2"/>
  <img src="https://img.shields.io/badge/Simulator-Gazebo_(gz--sim)-orange?style=flat-square" alt="Gazebo"/>
  <img src="https://img.shields.io/badge/LIO-FAST--LIO2-blue?style=flat-square" alt="FAST-LIO2"/>
  <img src="https://img.shields.io/badge/Mapping-OctoMap-success?style=flat-square" alt="OctoMap"/>
  <img src="https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square" alt="License"/>
</p>

A ROS 2 and Gazebo simulation where a UAV and a UGV collaboratively scan a warehouse and fuse their sensor data into a **single shared 3D octree** (the digital twin) inside a common `map` frame. 

The UAV estimates its own pose online using **FAST-LIO2** running purely on simulated lidar and synthetic IMU data—simulator ground truth is kept strictly for evaluation. I built this from the ground up across 10 incremental stages, verifying each piece with explicit pass/fail checks before moving on.

---

## Why I Built This
I wanted a modular, replaceable multi-robot mapping pipeline where swapping a simulated sensor for real hardware doesn't mean rewriting the stack. Everything communicates over standard ROS 2 topics with one clean TF tree, so the synthetic IMU or Gazebo `gpu_lidar` can be replaced directly with physical drivers.


https://github.com/user-attachments/assets/dde7c5c1-5562-48f3-99ad-7b71caa23e31


---

## Highlights

* **Unified 3D Map:** Merges UAV and UGV point clouds into one OctoMap octree (~298k nodes at `0.2 m` resolution), fed at **~19.7 Hz**.
* **Validated Odometry:** **0.109 m** 3D end-point error on a 9 m L-flight and **0.141 m** on a 12 m square (~1.2% of path length), with **394 / 394** lidar scans producing valid odometry.
* **Repeatable Runs:** Ground-truth flight paths agree to roughly **1 / 4 / 12 mm** (`x / y / z`) across repeated executions.
* **Staged Verification:** Built in 10 isolated stages, each validated before integration.

<!-- Add video link or demo embed here -->

---

## System Architecture

<img width="3785" height="1446" alt="rosgraph" src="https://github.com/user-attachments/assets/4344f6b1-8b25-4ef3-ab79-5486d668e3b8" />

