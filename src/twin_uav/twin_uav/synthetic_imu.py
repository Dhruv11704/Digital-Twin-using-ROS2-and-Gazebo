import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Imu

G = 9.80665

class synthetic_imu(Node):
    def __init__(self):
        super().__init__("synthetic_imu")
        self.subscription = self.create_subscription(Twist, '/uav/cmd_vel', self.cmd_vel_callback, 10)
        self.imu_pub = self.create_publisher(Imu, '/uav/imu' , 10)
        self.vx = 0.0
        self.vy = 0.0
        self.vz = 0.0
        self.vyaw = 0.0

        self.last_vx = 0.0
        self.last_vy = 0.0
        self.last_vz = 0.0

        self.yaw = 0.0

        self.rate_hz = 200.0
        self.dt = 1.0 / self.rate_hz
        self.timer = self.create_timer(self.dt, self.update)
        self.get_logger().info('synthetic imu started at 200hz')

    def cmd_vel_callback(self, msg: Twist):
        self.vx = msg.linear.x
        self.vy = msg.linear.y
        self.vz = msg.linear.z
        self.vyaw = msg.angular.z

    def update(self):
        ax = (self.vx - self.last_vx) / self.dt
        ay = (self.vy - self.last_vy) / self.dt
        az = (self.vz - self.last_vz) / self.dt

        az += G

        self.last_vx = self.vx
        self.last_vy = self.vy
        self.last_vz = self.vz

        self.yaw += self.vyaw * self.dt
        qz = math.sin(self.yaw / 2.0)
        qw = math.cos(self.yaw / 2.0)


        msg = Imu()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'imu_link'

        msg.linear_acceleration.x = ax
        msg.linear_acceleration.y = ay
        msg.linear_acceleration.z = az

        msg.angular_velocity.x = 0.0
        msg.angular_velocity.y = 0.0
        msg.angular_velocity.z = self.vyaw

        msg.orientation.x = 0.0
        msg.orientation.y = 0.0
        msg.orientation.z = qz
        msg.orientation.w = qw

        msg.linear_acceleration_covariance[0] = -1.0
        msg.angular_velocity_covariance[0] = -1.0
        msg.orientation_covariance[0] = -1.0

        self.imu_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = synthetic_imu()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
