import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String
from enum import Enum
import RPi.GPIO as GPIO
import time


class State(Enum):
    INIT = "init"
    OFF = "off"
    START = "start"
    SCOUTING = "scouting"
    BLOCK = "block"
    NAVIGATING = "navigating"
    HAZARD = "hazard"
    RETURNING = "returning"
    COMPLETED = "completed"
    ABORTED = "aborted"



class Music(Node):
    def __init__(self):
        super().__init__('music')
        self.tick_period = 1.0
        self.create_timer(self.tick_period, self.tick_callback)
        self.state = State.INIT
        self.prev = State.INIT


        GPIO.setmode(GPIO.BCM)
        self.buzz = 18
        GPIO.setup(self.buzz, GPIO.OUT)
        self.pwm = GPIO.PWM(self.buzz, 440)

    



        self.create_subscription(Bool, 'music/off_request', self.off_request, 10)
        self.create_subscription(Bool, 'music/start_request', self.start_request, 10)
        self.create_subscription(Bool, 'music/scouting_request', self.scouting_request, 10)
        self.create_subscription(Bool, 'music/block_request', self.block_request, 10)
        self.create_subscription(Bool, 'music/navigating_request', self.navigating_request, 10)
        self.create_subscription(Bool, 'music/hazard_request', self.hazard_request, 10)
        self.create_subscription(Bool, 'music/returning_request', self.returning_request, 10)
        self.create_subscription(Bool, 'music/completed_request', self.completed_request, 10)
        self.create_subscription(Bool, 'music/aborted_request', self.aborted_request, 10)

    
    def off_request(self, msg: Bool):
        self.state = State.OFF
    def start_request(self, msg: Bool):
        self.state = State.START
    def scouting_request(self, msg: Bool):
        self.state = State.SCOUTING
    def block_request(self, msg: Bool):
        self.state = State.BLOCK
    def navigating_request(self, msg: Bool):
        self.state = State.NAVIGATING
    def hazard_request(self, msg: Bool):
        self.state = State.HAZARD
    def returning_request(self, msg: Bool):
        self.state = State.RETURNING
    def completed_request(self, msg: Bool):
        self.state = State.COMPLETED
    def aborted_request(self, msg: Bool):
        self.state = State.ABORTED


    
    def tick_callback(self):
        if self.prev != self.state:
            if self.state == State.INIT:
                a = 0
            elif self.state == State.OFF:
                self.off_music()
            elif self.state == State.START:
                self.start_music()
            elif self.state == State.SCOUTING:
                self.scout_music()
            elif self.state == State.BLOCK:
                self.block_music()
            elif self.state == State.NAVIGATING:
                self.navigate_music()
            elif self.state == State.HAZARD:
                self.hazard_music()
            elif self.state == State.RETURNING:
                self.return_music()
            elif self.state == State.COMPLETED:
                self.complete_music()
            elif self.state == State.ABORTED:
                self.abort_music()
        elif self.state == State.SCOUTING:
            self.scout_music()
        elif self.state == State.NAVIGATING:
            self.navigate_music()
        elif self.state == State.RETURNING:
            self.return_music()
        
        self.prev = self.state


    def play_tone(self, note, duration):
        if note == 0:
            time.sleep(duration)
            return
        self.pwm.ChangeFrequency(note)
        self.pwm.start(50)
        time.sleep(duration)
        self.pwm.stop()

    
    def off_music(self):
        a = 1
    def start_music(self):
        # mario ckouintdon music
        notes = [(523, 0.2), (0, 0.8), (523, 0.2), (0, 0.8), (523, 0.2), (0, 0.8), (1046, 0.6)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)
    def block_music(self):
        notes = [(987, 0.1), (1318, 0.4)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)
    def hazard_music(self):
        notes = [(1318, 0.1), (1567, 0.2)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)
    def return_music(self):
        notes = [(784, 0.1), (880, 0.1), (987, 0.1), (1046, 0.3), (0, 1.0)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)
    def navigate_music(self):
        notes = [(784, 0.2), (0, 0.1), (784, 0.2), (0, 0.1), (932, 0.15), (1046, 0.15)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)
    def scout_music(self):
        self.play_tone(493, 0.1)
        time.sleep(0.05)
        self.play_tone(987, 0.1)
        time.sleep(0.05)

    def complete_music(self):
        notes = [(392, 0.15), (523, 0.15), (659, 0.15), (784, 0.15), 
                 (1046, 0.15), (1318, 0.15), (1567, 0.4), (1318, 0.4)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)

    def abort_music(self):
        notes = [(987, 0.1), (880, 0.1), (784, 0.1), (659, 0.3)]
        for freq, dur in notes:
            self.play_tone(freq, dur)
            time.sleep(0.02)




def main():
    rclpy.init()
    node = Music()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        GPIO.cleanup()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
