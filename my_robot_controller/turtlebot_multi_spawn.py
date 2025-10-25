#!/usr/bin/env python3
import math, rclpy, random, time
from rclpy.node import Node
from turtlesim.srv import Spawn, Kill
from std_srvs.srv import Empty  

N = 5 #tekrar sayısı
XR, YR = (1.0, 10.5), (1.0, 10.5) #turtlesim sahası
YAWR = (-math.pi, math.pi)
Delay = 1.2 #saniye olarak
class multi_spawn(Node):
    def __init__(self):
        super().__init__('turtlespawn_seq')
        self.spawn_cli = self.create_client(Spawn, '/spawn')
        self.kill_cli  = self.create_client(Kill,  '/kill')
        self.clear_cli = self.create_client(Empty, '/clear')
        self.spawn_cli.wait_for_service(10.0)
        self.kill_cli.wait_for_service(10.0)
        self.clear_cli.wait_for_service(10.0)
        self.prev = None

        
        try:   #başlangıçta yaratılan turtle1'i silmek için (opsiyonel)
            k = Kill.Request(); k.name = "turtle1"
            rclpy.spin_until_future_complete(self, self.kill_cli.call_async(k)) #turtle1 kill edildi mi emin olmak için
        except Exception as e:
            self.get_logger().warn(f"turtle1 kill atlandi: {e}")
        rclpy.spin_until_future_complete(self, self.clear_cli.call_async(Empty.Request()))
   

   
    def run(self):
        for _ in range(N):
            if self.prev: 
                k = Kill.Request(); k.name = self.prev
                rclpy.spin_until_future_complete(self, self.kill_cli.call_async(k))

            x = random.uniform(*XR); y = random.uniform(*YR); th = random.uniform(*YAWR)
            name = f"turtle_{random.randint(0,9999):04d}"  # 0 ile 9999 arasında değerler oluşturur 
            s = Spawn.Request(); s.x, s.y, s.theta, s.name = x, y, th, name
            f = self.spawn_cli.call_async(s)
            rclpy.spin_until_future_complete(self, f)
            self.prev = f.result().name
            self.get_logger().info(f"Spawned: {self.prev} @ ({x:.2f},{y:.2f})")
            time.sleep(Delay)  

def main():
    rclpy.init()
    node = multi_spawn()
    try:
        node.run() 
    finally:
        node.destroy_node(); rclpy.shutdown()

if __name__ == '__main__':
    main()

