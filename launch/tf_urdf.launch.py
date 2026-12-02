
import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node


def generate_launch_description():

    package_share = get_package_share_directory(
        'tf_lab'
    )

    urdf_file = os.path.join(
        package_share,
        'urdf',
        'diff_robot.urdf'
    )

    with open(urdf_file, 'r') as file:
        robot_description = file.read()

    rviz_arg = DeclareLaunchArgument(
        'rviz',
        default_value='false',
        description='Start RViz2'
    )

    diffbot_node = Node(
        package='tf_lab',
        executable='diffbot_odom',
        name='diffbot_odom',
        output='screen'
    )

    robot_state_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description
        }]
    )

    obstacle_node = Node(
        package='tf_lab',
        executable='obstacle_locater',
        name='obstacle_locater',
        output='screen'
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        condition=IfCondition(
            LaunchConfiguration('rviz')
        )
    )

    return LaunchDescription([
        rviz_arg,
        diffbot_node,
        robot_state_node,
        obstacle_node,
        rviz_node
    ])
