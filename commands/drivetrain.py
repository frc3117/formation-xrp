from commands import CommandInterface
from xrp import XRPReflectanceSensor, XRPServo
from subsystems import DrivetrainSS
import math


TAG = "Drivetrain:"
LINE_THRESHOLD = 0.7
AUTO_GAS = 0.37
AUTO_STEER = 0.21
CLAW_OPEN = 30
CLAW_CLOSE = 90

class DrivetrainCommand(CommandInterface):

    def __init__(
        self, btns: list[str],
        drivetrain: DrivetrainSS,
        servo: XRPServo
    ):
        """Needs two joystick, first steer and second gas"""
        super().__init__(btns)
        self.line = XRPReflectanceSensor()
        self.drive = drivetrain
        self.servo = servo
        self.gasValue = 0
        self.steerValue = 0
        self.clawState = CLAW_OPEN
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
            self.clawState = CLAW_OPEN
        elif leftComparison and not rightComparison:
            self.gasValue = AUTO_GAS
            self.steerValue = AUTO_STEER
            self.clawState = CLAW_OPEN
        elif not leftComparison and rightComparison:
            self.gasValue = AUTO_GAS
            self.steerValue = -AUTO_STEER
            self.clawState = CLAW_OPEN
        elif leftComparison and rightComparison:
            self.gasValue = 0
            self.steerValue = 0
            self.clawState = CLAW_CLOSE

        self.servo.setAngle(math.radians(self.clawState))
        self.drive.drive(self.gasValue,self.steerValue)

    def _trigger(self, btn_v: float, index: int = 0) -> None:
        _ = self.getComparison()

        if index == 0:
            self.steerValue = pow(btn_v, 3)
        elif index == 1:
            self.gasValue = btn_v

        self.drive.drive(self.gasValue,self.steerValue)
