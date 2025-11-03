#!/usr/bin/env python3
import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__('add_two_ints_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        return self.cli.call_async(self.req)


def main(args=None):
    rclpy.init(args=args)
    client = AddTwoIntsClient()

    if len(sys.argv) != 3:
        client.get_logger().info('Usage: ros2 run <pkg> add_two_ints_client X Y')
        return

    a, b = int(sys.argv[1]), int(sys.argv[2])
    future = client.send_request(a, b)
    rclpy.spin_until_future_complete(client, future)
    response = future.result()
    client.get_logger().info(f'Result of add_two_ints: {a} + {b} = {response.sum}')

    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
