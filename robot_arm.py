import numpy as np

class RobotArm:
    def __init__(self, name):
        self.name = name
        self.joints = np.zeros(6)  # 6 joints all starting at 0 degrees
        self.battery = 100

    def status(self):
        print("\n--- Robot Status ---")
        print("Name:", self.name)
        print("Battery:", self.battery, "%")
        for i, angle in enumerate(self.joints):
            print("Joint", i, ":", angle, "degrees")
        print("--------------------")
    def move_joint(self, joint_number, target_angle):
        if joint_number < 0 or joint_number > 5:
            print("Invalid joint! Choose 0 to 5")
            return
        if target_angle < 0 or target_angle > 180:
            print("Invalid angle! Choose 0 to 180 degrees")
            return
        
        print(self.name, "moving joint", joint_number, "to", target_angle, "degrees")
        self.joints[joint_number] = target_angle
        self.battery = self.battery - 2
        print("Battery remaining:", self.battery, "%")
    def reset(self):
        self.joints = np.zeros(6)
        self.battery = 100
        print(self.name, "reset to home position!")
arm = RobotArm("RoboArm-1")

arm.status()
arm.move_joint(0, 45)
arm.move_joint(1, 90)
arm.move_joint(2, 135)
arm.move_joint(7, 45)   # invalid joint test
arm.move_joint(0, 200)  # invalid angle test
arm.status()
arm.reset()
arm.status()
