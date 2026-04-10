import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer

class FKTest(Node):
    def __init__(self):
        super().__init__('fk_test')

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.timer = self.create_timer(1.0, self.lookup)

    def lookup(self):
        try:
            trans = self.tf_buffer.lookup_transform(
                'link1',   # parent frame
                'b',       # end effector
                rclpy.time.Time()
            )

            t = trans.transform.translation
            r = trans.transform.rotation

            self.get_logger().info(
                f"\nPosition:\n x={t.x:.3f}, y={t.y:.3f}, z={t.z:.3f}\n"
                f"Rotation (quat):\n x={r.x:.3f}, y={r.y:.3f}, z={r.z:.3f}, w={r.w:.3f}"
            )

        except Exception as e:
            self.get_logger().warn(f"Waiting for transform: {str(e)}")


def main():
    rclpy.init()
    node = FKTest()
    rclpy.spin(node)
    rclpy.shutdown()