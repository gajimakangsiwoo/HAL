import serial
import time
class SerialLayer:
    def __init__(self, port, baudrate=115200):
        self.ser = serial.Serial(port, baudrate)

    def send(self, cmd):
        self.ser.write((cmd + "\n").encode())

    def read(self):
        return self.ser.readline().decode().strip()
