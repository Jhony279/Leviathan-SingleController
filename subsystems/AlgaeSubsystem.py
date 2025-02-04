import wpilib
import phoenix6
import commands2
import time
import wpimath.controller
import wpimath.trajectory

from constants import SW, ELEC

class AlgaeSubsystemClass(commands2.Subsystem):
    def __init__(self) -> None:
        self.LimitSwitch = wpilib.DigitalInput(1)
        self.wristMotor = phoenix6.hardware.TalonFX(0)
        self.algaeintakeUppermotor = phoenix6.hardware.TalonFX(1)
        
        self.brakMode = phoenix6.signals.NeutralModeValue(1)
        self.algaeintakeUppermotor.setNeutralMode(self.brakMode)
        
        self.wristsPID = wpimath.controller.PIDController(.1, 0, 0)
        self.wristsPID.setTolerance(1)
        self.wristOffset = self.wristMotor.get_rotor_position().value
        
    def periodic(self) -> None:
        self.wristsEncoder = self.wristMotor.get_rotor_position().value - self.wristOffset
    
    def algaeoutake(self):
        # self.algaeintakeLowermotor.set(0.5)
        self.algaeintakeUppermotor.set(-1)
        
    def algaeintake(self):
        # self.algaeintakeLowermotor.set(-0.25)
        self.algaeintakeUppermotor.set(0.6)
    
    def algaestop(self):
        # if self.LimitSwitch.get():
        #     self.algaeintakeLowermotor.set(0)
        #     self.algaeintakeUppermotor.set(0)
        # else:
        #     self.algaeintakeLowermotor.set(0.05)
        #     self.algaeintakeUppermotor.set(-0.05)
        # self.algaeintakeLowermotor.set(0)
        self.algaeintakeUppermotor.set(0)
        
    def wristForward(self):
        self.wristMotor.set(0.2)
        
    def wristBackwards(self):
        self.wristMotor.set(-0.2)
        
    def algaeWristStop(self):
        print(self.wristsEncoder)
        self.wristMotor.set(0)