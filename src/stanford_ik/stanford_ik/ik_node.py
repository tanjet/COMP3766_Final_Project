import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose
from sensor_msgs.msg import JointState
import numpy as np

class IKNode(Node):
    def __init__(self):
        super().__init__('ik_node')

        self.sub = self.create_subscription(
            Pose,
            '/goal_pose',
            self.compute_ik,
            10
        )

        self.pub = self.create_publisher(
            JointState,
            '/joint_states',
            10
        )

    def compute_ik(self, msg):
        x = msg.position.x
        y = msg.position.y
        z = msg.position.z

        theta1 = np.arctan2(y, x)

        d1 = 0.335
        d2 = 0.135

        d3 = z - d1 - d2
        d3 = max(0.0, min(0.36, d3))

        joint = JointState()

    
        joint.header.stamp = self.get_clock().now().to_msg()

        joint.name = [
            'joint1', 'joint2', 'joint3',
            'joint4', 'joint5', 'joint6'
        ]

        joint.position = [
            float(theta1),
            0.0,
            float(d3),
            0.0,
            0.0,
            0.0
        ]

        self.pub.publish(joint)


def main():
    rclpy.init()
    node = IKNode()
    rclpy.spin(node)
    rclpy.shutdown()