#!/usr/bin/env python3
import math, rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn, Kill
from std_srvs.srv import Empty

# --- hızlı ayarlar ---
XR, YR   = (0.5, 10.5), (0.5, 10.5)  # kullanılacak alan
STEP     = 0.9                       # ızgara adımı
MARGIN   = 0.25                      # kenar boşluğu
ORIENT   = "checker"                 # "checker" | "same" | "random"

class Fill(Node):
    def __init__(self):
        super().__init__("fill")
        self.spawn = self.create_client(Spawn, "/spawn")
        self.kill  = self.create_client(Kill,  "/kill")
        self.clear = self.create_client(Empty, "/clear")
        for c in (self.spawn, self.kill, self.clear):
            c.wait_for_service(10.0)

    def _theta(self, i, j):
        if ORIENT == "same": return 0.0
        if ORIENT == "random":
            return ((i*997 + j*541) % 6283)/1000.0 - math.pi
        return 0.0 if (i+j)%2==0 else math.pi/2

    def run(self):
        # turtle1'i (varsa) öldür ve ekranı temizle
        try:
            fut = self.kill.call_async(Kill.Request(name="turtle1"))
            rclpy.spin_until_future_complete(self, fut)
        except: pass
        rclpy.spin_until_future_complete(self, self.clear.call_async(Empty.Request()))

        x0,x1 = XR[0]+MARGIN, XR[1]-MARGIN
        y0,y1 = YR[0]+MARGIN, YR[1]-MARGIN
        xs = [round(x0+i*STEP,4) for i in range(int((x1-x0)/STEP)+1)]
        ys = [round(y0+j*STEP,4) for j in range(int((y1-y0)/STEP)+1)]

        for i,x in enumerate(xs):
            for j,y in enumerate(ys):
                req = Spawn.Request(x=float(x), y=float(y), theta=self._theta(i,j), name=f"t_{i}_{j}")
                rclpy.spin_until_future_complete(self, self.spawn.call_async(req))
            rclpy.spin_once(self, timeout_sec=0.0)

def main():
    rclpy.init(); n=Fill(); n.run(); n.destroy_node(); rclpy.shutdown()
if __name__ == "__main__": main()
