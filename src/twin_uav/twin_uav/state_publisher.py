import math
import rclpy
from rclpy.node import Node
from twin_interface.msg import DroneState
msg = DroneState()

class state_publisher(Node):
    def __init__(self):
        super().__init__("state_publisher")
        self.publisher_ = self.create_publisher(DroneState, 'uav/state', 10)
        self.timer_period = 0.1 # 10 hz
        self.timer = self.create_timer(self.timer_period, self.timer_callback)
        self.t = 0

    def timer_callback(self):
        msg = DroneState()
       


        msg.x = 5.0 * math.sin(self.t)
        msg.y = 5.0 * math.cos(self.t)
        msg.height = 2.0 + 0.5 * math.sin(self.t * 0.5)
        msg.speed = 1.0

        self.publisher_.publish(msg)
        self.t += self.timer_period

def main(args = None):
    rclpy.init(args=args)
    node = state_publisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()