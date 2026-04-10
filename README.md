COMP3766 Final Project Repository
---------------------------------

This Repository contain the resources one must use in COMP3766 final project.

Devcontainer instructions:

Install VSCode, devcontainer extension and Docker.
Clone the repository:

    $ git clone git@github.com:vncprado/COMP3766.git

On Windows:

    $ git clone -c core.autocrlf=false https://github.com/vncprado/COMP3766.git

Open the folder in VSCode.
Select the option "Reopen in container" from the green square at the bottom or from the menu.  
Wait it finishing loading the folder in Docker (it can take a while).
Open a terminal. 

After this you should be able to open the browser on `localhost:6080` and see the GUI (RViz and Gazebo).  
If the GUI asks for a password: `vscode`.  

# Stanford Robot ROS2 Project

## Overview
This project implements a Stanford robotic manipulator using ROS2. It includes forward kinematics, inverse kinematics, and trajectory generation.

---

## Build Instructions
Open a terminal and type exact like below:

cd /workspaces/COMP3766_final_project
colcon build
source install/setup.bash
 
 ## Launch robot visualization 

 After building you can run this command to display the robot:

 ros2 launch stanford_resources display.launch.py

 ## Build Instructions
Open another terminal and type exact like below:

cd /workspaces/COMP3766_final_project
colcon build
source install/setup.bash

## Run ik_node

After building type below to run ik_node

ros2 run stanford_ik ik_node

## Run ik_test for testing

 ## Build Instructions
Open another terminal and type exact like below:

cd /workspaces/COMP3766_final_project
colcon build
source install/setup.bash

ros2 run stanford_tests ik_test

## Run fk_test for testing

 ## Build Instructions
Open another terminal and type exact like below:

cd /workspaces/COMP3766_final_project
colcon build
source install/setup.bash

ros2 run stanford_tests fk_test

## Trajectory Generation

 ## Build Instructions
Open another terminal and type exact like below:

cd /workspaces/COMP3766_final_project
colcon build
source install/setup.bash

ros2 run stanford_trajectory traj_node

## Robot Packages

stanford_resources: contains URDF, meshes, launch files
stanford_ik: contains the inverse kinematics node 
stanford_trajectory: trajectory generation

## Robot description

---


**Stanford Robot Manipulation System Using ROS2**

---

## 1. Introduction

This project implements a complete robotic manipulation system using ROS2. The system is based on the Stanford robot, which consists of a combination of revolute and prismatic joints. The goal of this project is to model the robot, compute forward and inverse kinematics, and generate motion trajectories.

The system is divided into multiple ROS2 packages that handle robot description, kinematics, and testing.

---

## 2. Robot Description

The robot is modeled using a URDF file that defines all links and joints. The Stanford robot consists of six joints, where five are revolute and one is prismatic.

The link structure follows a serial chain from the base to the end-effector. Mesh files are used to visualize each link in RViz.

The key parameters used in the robot model are:

- d1 = 0.335  
- d2 = 0.135  
- d3 = 0.36 (prismatic)  
- d4 = 0.03  
- d5 = 0.09  
- d6 = 0.06  

The robot is visualized using robot_state_publisher and RViz.

---

## 3. Forward Kinematics

Forward kinematics is implemented using the TF2 system in ROS2. The robot_state_publisher computes the transformations between links based on joint states.

A test node retrieves the transformation between the base and the end-effector and prints the position and orientation.

This verifies that the robot model and joint states produce correct spatial transformations.

---

## 4. Inverse Kinematics

The inverse kinematics node computes joint values given a desired end-effector pose.

The implementation uses a simplified analytical approach:

- The base rotation (θ1) is computed using atan2(y, x)
- The prismatic joint (d3) is computed from the z position

The resulting joint values are published as joint states to control the robot.

---

## 5. Trajectory Generation

A trajectory node generates smooth joint motion over time. This is implemented using sinusoidal functions to vary joint values continuously.

This allows visualization of dynamic robot motion and demonstrates time-based control.

---

## 6. Testing

Three test nodes were implemented:

- **Forward Kinematics Test**: retrieves and prints the end-effector pose
- **Inverse Kinematics Test**: publishes a goal pose
- **Trajectory Test**: generates continuous joint motion

These tests validate the functionality of each component.

---

## 7. Conclusion

This project successfully implements a complete robotic system using ROS2. The robot model, inverse kinematics, forward kinematics, and trajectory generation all function correctly.

The system demonstrates the integration of multiple ROS2 components to achieve robotic manipulation.



