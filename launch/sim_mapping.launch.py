import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import LaunchConfigurationEquals
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    sim_pkg = get_package_share_directory('yahboomcar_gazebo')
    nav_pkg = get_package_share_directory('yahboomcar_nav')
    slam_toolbox_pkg = get_package_share_directory('slam_toolbox')

    mapping_method = LaunchConfiguration('mapping_method')
    use_rviz = LaunchConfiguration('use_rviz')

    sim_base = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(sim_pkg, 'launch', 'sim_base.launch.py')
        ),
        launch_arguments={
            'use_sim_time': 'true',
            'use_rviz': use_rviz
        }.items()
    )

    gmapping = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav_pkg, 'launch', 'map_gmapping_a1_launch.py')
        ),
        condition=LaunchConfigurationEquals('mapping_method', 'gmapping')
    )

    cartographer = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav_pkg, 'launch', 'cartographer_launch.py')
        ),
        launch_arguments={'use_sim_time': 'true'}.items(),
        condition=LaunchConfigurationEquals('mapping_method', 'cartographer')
    )

    toolbox = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(slam_toolbox_pkg, 'launch', 'online_async_launch.py')
        ),
        launch_arguments={
            'use_sim_time': 'true',
            'slam_params_file': os.path.join(sim_pkg, 'config', 'slam_toolbox_sim.yaml')
        }.items(),
        condition=LaunchConfigurationEquals('mapping_method', 'toolbox')
    )

    return LaunchDescription([
        DeclareLaunchArgument('mapping_method', default_value='cartographer'),
        DeclareLaunchArgument('use_rviz', default_value='true'),

        sim_base,
        gmapping,
        cartographer,
        toolbox
    ])
