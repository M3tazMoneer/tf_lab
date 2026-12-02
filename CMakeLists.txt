cmake_minimum_required(VERSION 3.8)
project(tf_lab)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(tf2 REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(tf2_geometry_msgs REQUIRED)

add_executable(static_mounts src/static_mounts.cpp)
ament_target_dependencies(static_mounts rclcpp geometry_msgs tf2 tf2_ros tf2_geometry_msgs)
add_executable(obstacle_locater src/obstacle_locater.cpp)
ament_target_dependencies(obstacle_locater rclcpp geometry_msgs tf2 tf2_ros tf2_geometry_msgs)
add_executable(diffbot_odom src/diffbot_odom.cpp)
ament_target_dependencies(diffbot_odom rclcpp geometry_msgs tf2 tf2_ros tf2 tf2_geometry_msgs)


install(TARGETS
  static_mounts
  obstacle_locater
  diffbot_odom
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}/launch

)

install(DIRECTORY urdf
  DESTINATION share/${PROJECT_NAME}/urdf
)

install(DIRECTORY config
  DESTINATION share/${PROJECT_NAME}
)


ament_package()
