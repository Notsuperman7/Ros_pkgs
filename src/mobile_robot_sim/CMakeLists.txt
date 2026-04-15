cmake_minimum_required(VERSION 3.8)
project(mobile_robot_sim)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies - only C++ packages that provide CMake config files
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(controller_manager REQUIRED)
find_package(diff_drive_controller REQUIRED)
find_package(joint_state_broadcaster REQUIRED)
find_package(joint_trajectory_controller REQUIRED)

# Note: robot_state_publisher, joint_state_publisher, joint_state_publisher_gui, 
# rviz2, xacro, urdf, teleop_twist_keyboard are Python/executable packages
# They don't need find_package - they are runtime dependencies only
find_package(rclpy REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)

# Install directories
install(
  DIRECTORY urdf meshes launch rviz config models worlds
  DESTINATION share/${PROJECT_NAME}
)
install(PROGRAMS
  mobile_robot_sim/cmd_vel_converter.py
  mobile_robot_sim/gripper_command_node.py
  mobile_robot_sim/second_mechanism.py
  script/path_follower.py
  script/obstacle_avoidance.py
  script/move_obstacle.py
  mobile_robot_sim/odom_filter.py
  mobile_robot_sim/start_stop.py
  DESTINATION lib/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
