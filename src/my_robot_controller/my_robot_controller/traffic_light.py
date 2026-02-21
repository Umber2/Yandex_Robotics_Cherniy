#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import itertools


class trafficlight(Node):
    """
    Узел-издатель, который публикует состояние светофора.
    Последовательно меняет цвета: RED → YELLOW → GREEN → RED ...
    """
    
    def __init__(self):
        super().__init__('traffic_light')
        
        # Создаём Publisher для топика /traffic_light
        self.publisher_ = self.create_publisher(
            String,           # тип сообщения
            '/traffic_light', # имя топика (с ведущим слешем)
            10                # размер очереди
        )
        
        # Циклический итератор цветов светофора
        self.colors = itertools.cycle(['RED', 'YELLOW', 'GREEN'])
        self.current_color = next(self.colors)
        
        # Таймер для смены цвета каждые 3 секунды
        self.timer = self.create_timer(3.0, self.change_color)
        
        self.get_logger().info('Traffic Light запущен!')
    
    def change_color(self):
        """
        Публикует текущий цвет и переключает на следующий.
        """
        # Создаём и публикуем сообщение с текущим цветом
        msg = String()
        msg.data = self.current_color
        
        self.publisher_.publish(msg)
        self.get_logger().info(f'Светофор: {self.current_color}')
        
        # Переключаем на следующий цвет
        self.current_color = next(self.colors)


def main(args=None):
    rclpy.init(args=args)
    node = trafficlight()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()