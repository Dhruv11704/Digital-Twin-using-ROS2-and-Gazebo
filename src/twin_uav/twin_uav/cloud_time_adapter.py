import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.qos import (qos_profile_sensor_data, QoSProfile, ReliabilityPolicy, HistoryPolicy)
from sensor_msgs.msg import PointCloud2, PointField

SCAN_PERIOD = 0.1   
OUT = np.dtype({'names': ['x', 'y', 'z', 'intensity', 'ring', 'time'],
                'formats': ['<f4', '<f4', '<f4', '<f4', '<u2', '<f4'],
                'offsets': [0, 4, 8, 12, 16, 20], 'itemsize': 24})


class cloud_time_adapter(Node):
    def __init__(self):
        super().__init__('cloud_time_adapter')
        qos = QoSProfile(reliability=ReliabilityPolicy.RELIABLE,
                         history=HistoryPolicy.KEEP_LAST, depth=5)
        self.pub = self.create_publisher(PointCloud2, '/uav/lidar/points_timed', qos)
        self.create_subscription(PointCloud2, '/uav/lidar/points',
                                 self.cb, qos_profile_sensor_data)

    def cb(self, msg):
        src = np.dtype({'names': ['x', 'y', 'z', 'intensity'],
                        'formats': ['<f4'] * 4,
                        'offsets': [0, 4, 8, 12],
                        'itemsize': msg.point_step})
        a = np.frombuffer(bytes(msg.data), dtype=src)
        idx = np.arange(len(a))
        ring = (idx // msg.width).astype('<u2')                       # row 0..15
        tcol = ((idx % msg.width) / msg.width * SCAN_PERIOD).astype('<f4')
        ok = np.isfinite(a['x']) & np.isfinite(a['y']) & np.isfinite(a['z'])

        o = np.zeros(int(ok.sum()), dtype=OUT)
        o['x'], o['y'], o['z'] = a['x'][ok], a['y'][ok], a['z'][ok]
        o['intensity'] = a['intensity'][ok]
        o['ring'] = ring[ok]
        o['time'] = tcol[ok]
        data = o.tobytes()
        assert len(data) == 24 * len(o), (len(data), len(o))

        out = PointCloud2()
        out.header = msg.header
        out.height, out.width = 1, len(o)
        out.fields = [PointField(name=n, offset=off, datatype=dt, count=1)
                      for n, off, dt in [('x', 0, 7), ('y', 4, 7), ('z', 8, 7),
                                         ('intensity', 12, 7), ('ring', 16, 4),
                                         ('time', 20, 7)]]
        out.is_bigendian = False
        out.point_step, out.row_step = 24, 24 * len(o)
        out.is_dense = True
        out.data = data
        self.pub.publish(out)


def main():
    rclpy.init()
    node = cloud_time_adapter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
