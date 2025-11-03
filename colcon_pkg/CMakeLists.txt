cmake_minimum_required(VERSION 3.8)
project(colcon_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find Python and message dependencies
find_package(ament_cmake REQUIRED)
find_package(rclpy REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(turtlesim REQUIRED)
find_package(rosidl_default_generators REQUIRED) # For generating messages and services
find_package(action_msgs REQUIRED) # For action messages

set(action_files
  "action/MoveTurtle.action"
)

# Generate service and action files
rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/AddTwoInts.srv"
  ${action_files}
  DEPENDENCIES action_msgs
)

# Install all Python scripts inside script/
file(GLOB PYTHON_SCRIPTS "script/*.py")

install(
  PROGRAMS
    ${PYTHON_SCRIPTS}
  DESTINATION lib/${PROJECT_NAME}
)

# Install the srv and action directories
install(
  DIRECTORY srv
  DESTINATION share/${PROJECT_NAME}
)

install(
  DIRECTORY action
  DESTINATION share/${PROJECT_NAME}
)

install(
  DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Lint support (optional but safe to leave in)
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_export_dependencies(rosidl_default_runtime)


ament_package()
