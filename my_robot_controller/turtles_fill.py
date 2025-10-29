#!/usr/bin/env python3
import rclpy, random, math, time
from turtlesim.srv import Spawn, Kill
from std_srvs.srv import Empty

XR, YR = (0.5, 10.5), (0.5, 10.5)   
MARGIN = 0.25                       
ORIENT = "random"                   

def main():
    rclpy.init()
    n = rclpy.create_node("spawn_forever_1hz")
    spawn = n.create_client(Spawn, "/spawn")
    kill  = n.create_client(Kill,  "/kill")
    clear = n.create_client(Empty, "/clear")
    for c in (spawn, kill, clear): c.wait_for_service(10.0)

    try: rclpy.spin_until_future_complete(n, kill.call_async(Kill.Request(name="turtle1")))
    except: pass
    rclpy.spin_until_future_complete(n, clear.call_async(Empty.Request()))

    x0, x1 = XR[0] + MARGIN, XR[1] - MARGIN
    y0, y1 = YR[0] + MARGIN, YR[1] - MARGIN

    k = 0
    while rclpy.ok():
        x = random.uniform(x0, x1)
        y = random.uniform(y0, y1)
        th = 0.0 if ORIENT == "same" else random.uniform(-math.pi, math.pi)
        req = Spawn.Request(x=float(x), y=float(y), theta=th, name=f"t_{k}")
        rclpy.spin_until_future_complete(n, spawn.call_async(req))
        k += 1
        time.sleep(1.0)  

    n.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
