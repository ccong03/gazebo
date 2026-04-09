cmake_minimum_required(VERSION 3.8)
project(yahboomcar_gazebo)

find_package(ament_cmake REQUIRED)

install(DIRECTORY
  launch
  urdf
  worlds
  config
  maps
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
