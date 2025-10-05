from .serial_layer import SerialLayer
from .INA219 import INA219

class HardwareLayer(SerialLayer):
    def __init__(self, port="/dev/ttyUSB0"):
        self.serial = SerialLayer(port)
        self.ina219 = INA219()
        self.state = "NONE"

    def get_ina219(self) -> INA219:
        self.serial.send("GET_INA219")
        response = self.serial.read()
        if response:
            self.ina219 = INA219.from_csv(response)
        return self.ina219

    def get_state(self) -> str:
        self.serial.send("GET_STATE")
        state = self.serial.read()
        if state in ["SEND", "RECEIVE", "NONE"]:
            self.state = state
        return self.state

    def set_send(self):
        self.serial.send("SET_SEND")
        self.state = "SEND"

    def set_receive(self):
        self.serial.send("SET_RECEIVE")
        self.state = "RECEIVE"
