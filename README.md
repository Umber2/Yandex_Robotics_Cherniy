# Yandex_Robotics_Cherniy
# Exam Robot
├── exam_robot/

│   ├── battery_node.py

│   ├── distance_sensor.py

│   ├── robot_controller.py

│   └── status_display.py

#запуск
cd ros2_ws

colcon build --packages-select exam_robot

source install/setup.bash

ros2 launch exam_robot robot_system.launch.py

#Архитектура
battery_node - аккумулятор
distance_sensor - датчик расстояния
robot_controller - контроллер робота
status_display- статус при некоторых условиях
