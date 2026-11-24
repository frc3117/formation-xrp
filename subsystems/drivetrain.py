from xrp import XRPMotor

from .subsystemInterface import SubsystemInterface


class DrivetrainSS(SubsystemInterface):

    def __init__(self, leftChannel: int, rightChannel: int) -> None:
        super().__init__()
        self.leftMotor = XRPMotor(leftChannel)
        self.rightMotor = XRPMotor(rightChannel)
        self.rightMotor.setInverted(True)
        self.steerValue = 0
        self.gasValue = 0

    def drive(self, gasValue: float, steerValue: float) -> None:
        self.leftMotor.set(gasValue - steerValue)
        self.rightMotor.set(gasValue + steerValue)
