#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from rcl_interfaces.msg import SetParametersResult
from example_interfaces.msg import Int64


class NumberPublisherNode(Node):
    def __init__(self):
        super().__init__("number_publisher")

        # Declare parameters
        self.declare_parameter("number", 2)
        self.declare_parameter("timer_period", 1.0)

        # Get parameters
        self.number_ = self.get_parameter("number").value
        self.timer_period_ = self.get_parameter("timer_period").value

        # ✅ FIXED: correct callback API
        self.add_on_set_parameters_callback(self.parameters_callback)

        # Publisher
        self.number_publisher_ = self.create_publisher(Int64, "number", 10)

        # Timer
        self.number_timer_ = self.create_timer(self.timer_period_, self.publish_number)

        self.get_logger().info("Number publisher has been started.")

    def publish_number(self):
        msg = Int64()
        msg.data = self.number_
        self.number_publisher_.publish(msg)

    # ✅ FIXED: must return SetParametersResult
    def parameters_callback(self, params: list[Parameter]):
        for param in params:
            if param.name == "number":
                self.number_ = param.value
                self.get_logger().info(f"Parameter 'number' changed to {self.number_}")

        return SetParametersResult(successful=True)


def main(args=None):
    rclpy.init(args=args)
    node = NumberPublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()