import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
from gz.transport import Node as GzNode
from gz.msgs.pose_v_pb2 import Pose_V

MODELS = {'ugv': 'ugv/base_link'}


class ground_tf(Node):
    def __init__(self):
        super().__init__('ground_tf')
        self.br = TransformBroadcaster(self)
        self.gz = GzNode()
        self.gz.subscribe(Pose_V, '/world/warehouse/pose/info', self.cb)

    def cb(self, msg):
        for p in msg.pose:
            if p.name in MODELS:
                t = TransformStamped()
                t.header.stamp.sec = msg.header.stamp.sec
                t.header.stamp.nanosec = msg.header.stamp.nsec
                t.header.frame_id = 'map'
                t.child_frame_id = MODELS[p.name]
                t.transform.translation.x = p.position.x
                t.transform.translation.y = p.position.y
                t.transform.translation.z = p.position.z
                t.transform.rotation.x = p.orientation.x
                t.transform.rotation.y = p.orientation.y
                t.transform.rotation.z = p.orientation.z
                t.transform.rotation.w = p.orientation.w
                self.br.sendTransform(t)


def main():
    rclpy.init()
    node = ground_tf()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()
