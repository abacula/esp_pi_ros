import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TestLights(Node):
    def __init__(self):
        super().__init__('state_test')
        
        self.state_publisher = self.create_publisher(String, 'light_state', 10)
        self.test_timer = self.create_timer(1.0, self.state_timer)
        
    
    def state_timer(self):
        state = String()
        state.data = "pulse"
        self.state_publisher.publish(state)
        
    
def main(args=None):
    rclpy.init(args=args)
    node = TestLights()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    
if __name__=='__main__':
    main()
        
