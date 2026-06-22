import rclpy
from rclpy.node import Node
from std_msgs.msg import String
# For esp
import serial

class TestLights(Node):
    def __init__(self):
        super().__init__('test_lights')
        # Initialize serial communication with ESP32
        self.esp = serial.Serial('/dev/ttyUSB0', 115200, timeout=1)
        self.baseline_esp_state = "baseline"
        self.send_to_esp(self.baseline_esp_state)
        self.state_subscriber = self.create_subscription(String, 'light_state', self.light_state_cb, 10)
    
    def send_to_esp(self, state):
        self.esp.write(f'{state}\n'.encode('utf-8'))
        
    def light_state_cb(self, msg):
        state = msg.data
        self.send_to_esp(state)
        
    
def main(args=None):
    rclpy.init(args=args)
    node = TestLights()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    
if __name__=='__main__':
    main()
        
