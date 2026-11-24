from commands import CommandInterface
from xrp import XRPServo
import math

class ArmCommand(CommandInterface):

    def __init__(self, btn_id: list[str]):
        super().__init__(btn_id)
        self.servo = XRPServo(4)
        self.servo.setAngle(math.radians(160))

    def _trigger(self, btn_v: bool, index: int = 0) -> None:
        if btn_v == 0: return

        if index == 0:
            print("90")
            self.servo.setAngle(math.radians(160))
        elif index == 1:
            print("60")
            self.servo.setAngle(math.radians(130))
        elif index == 2:
            print("30")
            self.servo.setAngle(math.radians(100))
