import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    twin_share = get_package_share_directory('twin_gazebo')
    fast_lio_share = get_package_share_directory('fast_lio')

    args = [DeclareLaunchArgument(n, default_value=v) for n, v in
            [('spawn_x', '0.0'), ('spawn_y', '0.0'), ('spawn_z', '0.52'), ('spawn_yaw', '0.0')]]

    map_tf = Node(package='tf2_ros', executable='static_transform_publisher',
                  arguments=['--x', LaunchConfiguration('spawn_x'),
                             '--y', LaunchConfiguration('spawn_y'),
                             '--z', LaunchConfiguration('spawn_z'),
                             '--roll', '0', '--pitch', '0',
                             '--yaw', LaunchConfiguration('spawn_yaw'),
                             '--frame-id', 'map', '--child-frame-id', 'camera_init'])

    fast_lio = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(fast_lio_share, 'launch', 'mapping.launch.py')),
        launch_arguments={
            'config_path': os.path.join(twin_share, 'config'),
            'config_file': 'fast_lio_gazebo.yaml',
            'use_sim_time': 'true',
            'rviz': 'true',
        }.items())

    return LaunchDescription(args + [map_tf, fast_lio])