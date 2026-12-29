import math
import rclpy
from rclpy.node import Node
from twin_interface.msg import DroneState
msg = DroneState()

class state_listener(Node):
    def __init__(self):
        super().__init__("state_listener")
        self.subscription = self.create_subscription(DroneState, '/uav/state', self.listener_callback, 10)

    def listener_callback(self, msg):
        self.get_logger().info(
            f'drone state : x = {msg.x : .2f} y : {msg.y : .2f}'
            f'height : {msg.height : .2f} speed{msg.speed : .2f}'
        )

def main(args=None):
    rclpy.init(args=args)
    node = state_listener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()