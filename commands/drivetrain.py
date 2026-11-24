from commands import CommandInterface
from xrp import XRPMotor, XRPReflectanceSensor

TAG = "Drivetrain:"
LINE_THRESHOLD = 0.7
AUTO_GAS = 0.37
AUTO_STEER = 0.21

class DrivetrainCommand(CommandInterface):

    def __init__(
        self, btns: list[str]
    ):
        """Needs two joystick, first steer and second gas"""
        super().__init__(btns)
        self.leftMotor = XRPMotor(0)
        self.rightMotor = XRPMotor(1)
        self.rightMotor.setInverted(True)
        self.line = XRPReflectanceSensor()
        self.steerValue = 0
        self.gasValue = 0
        print(f"{TAG} Initialized")

    def update(self) -> None:
        pass

    def getComparison(self):
        left = self.line.getLeftReflectanceValue()
        leftComparison = left > LINE_THRESHOLD
        right = self.line.getRightReflectanceValue()
        rightComparison = right > LINE_THRESHOLD

        print(f"Left: {left}, Right: {right}")

        return leftComparison, rightComparison

    def autonomous(self):
        leftComparison, rightComparison = self.getComparison()

        if not leftComparison and not rightComparison:
            self.gasValue = AUTO_GAS
            self.steerValue = 0
        elif leftComparison and not rightComparison:
            self.gasValue = AUTO_GAS
            self.steerValue = AUTO_STEER
        elif not leftComparison and rightComparison:
            self.gasValue = AUTO_GAS
            self.steerValue = -AUTO_STEER
        elif leftComparison and rightComparison:
            self.gasValue = 0
            self.steerValue = 0

        self._drive()

    def _drive(self) -> None:
        self.leftMotor.set(self.gasValue - self.steerValue)
        self.rightMotor.set(self.gasValue + self.steerValue)

    def _trigger(self, btn_v: float, index: int = 0) -> None:
        _ = self.getComparison()

        if index == 0:
            self.steerValue = pow(btn_v, 3)
        elif index == 1:
            self.gasValue = btn_v

        self._drive()
