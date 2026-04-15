from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument, TimerAction
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
from launch.actions import SetEnvironmentVariable
from ros_gz_interfaces.srv import SetEntityPose

def generate_launch_description():
    pkg_share = get_package_share_directory('mobile_robot_sim')
    model_path = os.path.join(pkg_share, 'urdf', 'mobile_robot.urdf')
    track_model_path = os.path.join(pkg_share, 'models', 'snake_track', 'model.sdf')
    world_path = os.path.join(pkg_share, 'worlds', 'world.sdf')

    use_sim_time = LaunchConfiguration('use_sim_time')
    use_arm = LaunchConfiguration('use_arm')
    use_gripper = LaunchConfiguration('use_gripper')

    with open(model_path, 'r') as f:
        robot_desc = f.read()

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_desc,
            'use_sim_time': use_sim_time
        }]
    )
    SetEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=os.path.dirname(pkg_share)
    ),

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py'
            )
        ),
        launch_arguments={'gz_args': f'-r {world_path}'}.items()
    )

    bridge_gz = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
            '/ir_right@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/ir_left@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU',
            '/tof_front_left@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/tof_front_center@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/tof_front_right@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
            '/world/default/set_pose@ros_gz_interfaces/srv/SetEntityPose'
        ],
        remappings=[
            ('/world/empty/model/mobile_robot/joint_state', 'joint_states'),
        ],
        parameters=[{'use_sim_time': use_sim_time}],
        output='screen'
    )
    gripper_command_node = Node(
        package='mobile_robot_sim',
        executable='gripper_command_node.py',
        name='gripper_command_node',
        output='screen'
    )


    mechanism_command_node = Node(
        package='mobile_robot_sim',
        executable='second_mechanism.py',
        name='mechanism_command_node',
        output='screen'
    )

    odom_filter = Node(
        package='mobile_robot_sim',
        executable='odom_filter.py',
        name='odom_filter',
        output='screen'
    )

    spawn_track = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-file', track_model_path,
            '-name', 'snake_track',
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.0'
        ],
        output='screen'
    )

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-file', model_path,
            '-name', 'mobile_robot',
            '-x', '-2.5',
            '-y', '-1.0',
            '-z', '0.1',
            '-Y', '0.0'
        ],
        output='screen'
    )

    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'joint_state_broadcaster',
            '--controller-manager',
            '/controller_manager'
        ],
        output='screen',
    )

    mecanum_drive_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'mecanum_drive_controller',
            '--controller-manager',
            '/controller_manager'
        ],
        output='screen',
    )

    arm_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'arm_controller',
            '--controller-manager',
            '/controller_manager'
        ],
        output='screen',
        condition=IfCondition(use_arm)
    )

    gripper_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'gripper_controller',
            '--controller-manager',
            '/controller_manager'
        ],
        output='screen',
        condition=IfCondition(use_gripper)
    )

    cmd_vel_converter_node = Node(
        package='mobile_robot_sim',
        executable='cmd_vel_converter.py',
        name='cmd_vel_converter',
        output='screen'
    )

    start_stop = Node(
        package='mobile_robot_sim',
        executable='start_stop.py',
        name='start_stop',
        output='screen'
    )

    

    delayed_track = TimerAction(
        period=2.0,
        actions=[spawn_track]
    )

    delayed_robot = TimerAction(
        period=4.0,
        actions=[spawn_robot]
    )

    delayed_controllers = TimerAction(
        period=8.0,
        actions=[
            joint_state_broadcaster_spawner,
            mecanum_drive_controller_spawner,
            arm_controller_spawner,
            gripper_controller_spawner,
            cmd_vel_converter_node,
        ]
    )

    delayed_move_obstacle = TimerAction(
    period=6.0,
    actions=[
        Node(
            package='mobile_robot_sim',
            executable='move_obstacle.py',
            name='move_obstacle',
            output='screen'
        )
    ]
    )
    ekf_config = os.path.join(pkg_share, 'config', 'ekf.yaml')

    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[ekf_config, {'use_sim_time': use_sim_time}]
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation time'
        ),
        DeclareLaunchArgument(
            'use_arm',
            default_value='true',
            description='Enable arm controller'
        ),
        DeclareLaunchArgument(
            'use_gripper',
            default_value='true',
            description='Enable gripper controller'
        ),

        SetEnvironmentVariable(
            name='GZ_SIM_RESOURCE_PATH',
            value=os.path.dirname(pkg_share)
        ),

        robot_state_publisher_node,
        gazebo,
        bridge_gz,
        delayed_track,
        delayed_robot,
        delayed_controllers,
        #gripper_command_node,
        #mechanism_command_node,
        ekf_node,
        odom_filter,
        delayed_move_obstacle,
        start_stop,
    ])