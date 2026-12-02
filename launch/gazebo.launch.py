
import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction, SetEnvironmentVariable
from launch_ros.actions import Node

def generate_launch_description():

    # 1. Find our robot package
    pkg_path = get_package_share_directory('tf_lab')

    # 2. Find the Gazebo URDF
    urdf_file = os.path.join(
        pkg_path,
        'urdf',
        'diff_robot_gazebo.urdf'
    )

    # 3. Read the robot description
    with open(urdf_file, 'r') as file:
        robot_description = file.read()

    # 4. Start Gazebo Fortress
    gazebo = ExecuteProcess(
        cmd=['ign', 'gazebo', '-r', 'empty.sdf'],
        output='screen'
    )

    gazebo_plugin_path = SetEnvironmentVariable(
    name='IGN_GAZEBO_SYSTEM_PLUGIN_PATH',
    value='/opt/ros/humble/lib:' +
    os.environ.get('IGN_GAZEBO_SYSTEM_PLUGIN_PATH', '')
    )
    
    # 5. Publish robot description and TF
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': True
        }]
    )

    # 6. Spawn diffbot into Gazebo
    spawn_robot = Node(
        package='ros_ign_gazebo',
        executable='create',
        arguments=[
            '-name', 'diffbot',
            '-topic', 'robot_description',
            '-z', '0.12'
        ],
        output='screen'
    )

    # 7. Activate joint state broadcaster
    joint_state_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'joint_state_broadcaster',
            '--controller-manager',
            '/controller_manager'
        ],
        output='screen'
    )

    # 8. Activate differential drive controller
    diff_drive_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'diff_drive_controller',
            '--controller-manager',
            '/controller_manager'
        ],
        output='screen'
    )

    clock_bridge = Node(
    package='ros_gz_bridge',
    executable='parameter_bridge',
    arguments=[
        '/clock@rosgraph_msgs/msg/Clock[ignition.msgs.Clock'
    ],
    output='screen'
    )

    # 9. Return all launch actions
    return LaunchDescription([
        gazebo_plugin_path,
        gazebo,
        robot_state_publisher,
        clock_bridge,

        TimerAction(
            period=3.0,
            actions=[spawn_robot]
        ),

        TimerAction(
            period=8.0,
            actions=[joint_state_spawner]
        ),

        TimerAction(
            period=12.0,
            actions=[diff_drive_spawner]
        )
    ])