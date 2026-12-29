from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node 
import os
from ament_index_python.packages import get_package_share_directory
from launch.actions import SetEnvironmentVariable
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    pkg_share = get_package_share_directory('twin_gazebo')
    world_path = os.path.join(pkg_share, 'worlds', 'warehouse.sdf')
    bridge_config = os.path.join(pkg_share, 'config', 'ros_gz_bridge.yaml')

    gazebo = ExecuteProcess(
        cmd = ['gz', 'sim', world_path],
        output = 'screen')
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        parameters=[{'config_file': bridge_config}, {'use_sim_time': True}],
        output='screen')
    env = SetEnvironmentVariable('GZ_SIM_RESOURCE_PATH', '/home/dhruv/.gz/fuel/fuel.gazebosim.org/openrobotics/models:' + os.path.join(pkg_share, 'models'))

    lidar_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        parameters=[{'use_sim_time': True}],
        arguments=[
        '--x', '0', '--y', '0', '--z', '0.08',
        '--roll', '0', '--pitch', '0', '--yaw', '0',
        '--frame-id', 'base_link', '--child-frame-id', 'lidar_link',],)          

    imu_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        parameters=[{'use_sim_time': True}],
        arguments=['--x', '0', '--y', '0', '--z', '0.02',
                 '--roll', '0', '--pitch', '0', '--yaw', '0',
                '--frame-id', 'base_link', '--child-frame-id', 'imu_link',],)

    sensor_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        parameters=[{'use_sim_time': True}],
        arguments=[
        '--x', '0', '--y', '0', '--z', '0',
        '--roll', '0', '--pitch', '0', '--yaw', '0',
        '--frame-id', 'lidar_link', '--child-frame-id', 'uav/lidar_link/gpu_lidar_sensor',],)
    ugv_lidar_tf = Node(package='tf2_ros', executable='static_transform_publisher',
        arguments=['--x','0','--y','0','--z','0.2','--roll','0','--pitch','0','--yaw','0',
               '--frame-id','ugv/base_link','--child-frame-id','ugv/lidar_link'])
    ugv_sensor_tf = Node(package='tf2_ros', executable='static_transform_publisher',
        arguments=['--x','0','--y','0','--z','0','--roll','0','--pitch','0','--yaw','0',
               '--frame-id','ugv/lidar_link','--child-frame-id','ugv/lidar_link/gpu_lidar_sensor'])
    
    return LaunchDescription([gazebo, bridge, env, imu_tf, lidar_tf, sensor_tf, ugv_lidar_tf, ugv_sensor_tf])

