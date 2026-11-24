from commands import CommandInterface
from xrp import XRPServo
import math

class ClawCommand(CommandInterface):

    def __init__(self, btn_id: list[str]):
        super().__init__(btn_id)
        self.servo = XRPServo(5)

    def _trigger(self, btn_v: bool, index: int = 0) -> None:
        if btn_v == 0: return

        if index == 0:
            print("90")
            self.servo.setAngle(math.radians(30))
        elif index == 1:
            print("60")
            self.servo.setAngle(math.radians(90))
