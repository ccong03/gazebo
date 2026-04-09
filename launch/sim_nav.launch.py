import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import SetRemap


def generate_launch_description():
    sim_pkg = get_package_share_directory('yahboomcar_gazebo')
    nav_pkg = get_package_share_directory('yahboomcar_nav')

    sim_base = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(sim_pkg, 'launch', 'sim_base.launch.py')
        ),
        launch_arguments={
            'use_sim_time': 'true',
            'use_rviz': 'true'
        }.items()
    )

    nav2 = GroupAction([
        SetRemap(src='/cmd_vel', dst='/mecanum_controller/reference_unstamped'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(nav_pkg, 'launch', 'navigation_dwa_launch.py')
            ),
            launch_arguments={
                'use_sim_time': 'true',
                'map': os.path.join(sim_pkg, 'maps', 'yahboomcar_sim.yaml'),
                'params_file': os.path.join(sim_pkg, 'config', 'dwa_nav_params_sim.yaml')
            }.items()
        )
    ])

    return LaunchDescription([
        sim_base,
        nav2
    ])
