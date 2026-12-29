import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data, QoSProfile, ReliabilityPolicy, HistoryPolicy
from sensor_msgs.msg import PointCloud2

SOURCES = ['/cloud_registered_body', '/ugv/lidar/points']   


class CloudMux(Node):
    def __init__(self):
        super().__init__('cloud_mux')
        qos = QoSProfile(reliability=ReliabilityPolicy.RELIABLE,
                         history=HistoryPolicy.KEEP_LAST, depth=10)
        self.pub = self.create_publisher(PointCloud2, '/twin/cloud_in', qos)
        for topic in SOURCES:
            self.create_subscription(PointCloud2, topic, self.cb, qos_profile_sensor_data)

    def cb(self, msg):
        f = {x.name: x.offset for x in msg.fields}
        if (f.get('x'), f.get('y'), f.get('z')) != (0, 4, 8):
            self.get_logger().error(f'unexpected xyz offsets in {msg.header.frame_id}: {f}')
            return
        rows = np.frombuffer(bytes(msg.data), dtype=np.uint8).reshape(-1, msg.point_step)
        xyz = np.ascontiguousarray(rows[:, :12]).view('<f4')
        keep = np.isfinite(xyz).all(axis=1)
        out = PointCloud2()
        out.header = msg.header                    
        out.fields = msg.fields
        out.is_bigendian = msg.is_bigendian
        out.point_step = msg.point_step
        out.height, out.width = 1, int(keep.sum())
        out.row_step = out.point_step * out.width
        out.is_dense = True
        out.data = rows[keep].tobytes()
        self.pub.publish(out)


def main():
    rclpy.init()
    node = CloudMux()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
