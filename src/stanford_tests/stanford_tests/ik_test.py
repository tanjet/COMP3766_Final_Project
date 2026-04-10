import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose

class IKTest(Node):
    def __init__(self):
        super().__init__('ik_test')

        self.pub = self.create_publisher(Pose, '/goal_pose', 10)
        self.timer = self.create_timer(2.0, self.send)
        self.step = 0

    def send(self):
        msg = Pose()

        if self.step == 0:
            msg.position.x = 0.2
            msg.position.y = 0.2
            msg.position.z = 0.5
        else:
            msg.position.x = 0.3
            msg.position.y = 0.0
            msg.position.z = 0.4

        msg.orientation.w = 1.0

        self.pub.publish(msg)

        self.step = 1 - self.step

def main():
    rclpy.init()
    node = IKTest()
    rclpy.spin(node)
    rclpy.shutdown()