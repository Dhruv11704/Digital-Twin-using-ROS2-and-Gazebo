import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu

TOLERANCE = 0.3

class imu_static_node(Node):
    def __init__(self):
        super().__init__("imu_static_node")
        self.subscription = self.create_subscription(Imu, '/uav/imu', self.callback, 10)
        self.sample_count = 0
        self.required_samples = 20

    def callback(self, msg: Imu):
        self.sample_count += 1
        ax, ay, az = (msg.linear_acceleration.x,
                      msg.linear_acceleration.y,
                      msg.linear_acceleration.z)

        self.get_logger().info(f'accel: x={ax:.3f} y={ay:.3f} z={az:.3f}')
        if self.sample_count <= self.required_samples:
            expect_z = 9.80665
            ok = (abs(ax) < TOLERANCE and 
                  abs(ay) < TOLERANCE and 
                  abs(az - expect_z) < TOLERANCE)

            if ok:
                self.get_logger().info(
                    f'PASS: static accel reads ~[0, 0, +{expect_z:.2f}] as expected.')
            else:
                self.get_logger().error(
                    f'FAIL: expected ~[0,0,+{expect_z:.2f}], '
                    f'got [{ax:.3f}, {ay:.3f}, {az:.3f}]. '
                    f'Check gravity sign/convention before proceeding to FAST-LIO2.')

            rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = imu_static_node()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
        