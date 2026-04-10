import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
import numpy as np

class TrajectoryNode(Node):
    def __init__(self):
        super().__init__('trajectory_node')

        self.pub = self.create_publisher(
            JointState,
            '/joint_states',
            10
        )

        self.timer = self.create_timer(0.1, self.update)

        self.step = 0
        self.steps = 50

        self.q_start = np.array([0, 0, 0, 0, 0, 0])
        self.q_end   = np.array([1.0, 0, 0.2, 0, 0, 0])

    def update(self):
        alpha = self.step / self.steps

        q = (1 - alpha) * self.q_start + alpha * self.q_end

        msg = JointState()
        msg.name = [
            'joint1','joint2','joint3',
            'joint4','joint5','joint6'
        ]
        msg.position = q.tolist()

        self.pub.publish(msg)

        self.step += 1
        if self.step > self.steps:
            self.step = 0


def main():
    rclpy.init()
    node = TrajectoryNode()
    rclpy.spin(node)
    rclpy.shutdown()