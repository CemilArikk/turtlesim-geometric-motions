#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

class AxisMove(Node):
    def __init__(self):
        super().__init__("axis_move")
        self.goal_x = self.declare_parameter("goal_x", 10.0).value
        self.goal_y = self.declare_parameter("goal_y", 5.0).value
        self.speed  = self.declare_parameter("speed", 1.0).value
        self.stage, self.pose = "x", None

        self.sub = self.create_subscription(Pose, "/turtle1/pose", self.pose_cb, 10)
        self.pub = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.timer = self.create_timer(0.05, self.move)

    def pose_cb(self, msg): self.pose = msg

    def move(self):
        if not self.pose: return
        msg = Twist()

        if self.stage == "x":
            dx = self.goal_x - self.pose.x
            msg.linear.x = self.speed * (1 if dx > 0 else -1)
            if abs(dx) < 0.05: self.stage = "y"
        elif self.stage == "y":
            dy = self.goal_y - self.pose.y
            msg.linear.x = self.speed * (1 if dy > 0 else -1)
            if abs(dy) < 0.05: msg.linear.x = 0; self.stage = "done"

        if self.stage == "done": msg.linear.x = 0
        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(AxisMove())
    rclpy.shutdown()

if __name__ == "__main__":
    main()
