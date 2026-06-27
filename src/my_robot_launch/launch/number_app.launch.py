from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    ld = LaunchDescription()

    param_config = os.path.join(get_package_share_directory("my_robot_launch"),
                                 "yaml_config", "number_app.yaml")

    number_pubisher = Node(
        package="my_py_pkg",
        executable="number_publisher",
        name="my_number_publisher",
        remappings=[("/number", "/my_number")],
        # parameters=[
        #     {"number": 12},
        #     {"timer_period": 1.4}
        # ]
        parameters=[param_config]
    )

    number_counter = Node(
        package="my_cpp_pkg",
        executable="number_counter",
        name="my_number_counter",
        remappings=[("/number", "/my_number")]
    )

    ld.add_action(number_pubisher)
    ld.add_action(number_counter)

    return ld