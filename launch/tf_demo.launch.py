
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():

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

    static_node = Node(
        package='tf_lab',
        executable='static_mounts',
        name='static_mounts',
        output='screen'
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
        static_node,
        obstacle_node,
        rviz_node
    ])