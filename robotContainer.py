from wpilib import XboxController
from wpilib import SmartDashboard
import subsystems.DrivetrainSubsystem
import commands2

# Constants
from constants import OP, ELEC

# Subsystems
import subsystems.IntakeSubsystem
import subsystems.WristSubsystem
import subsystems.ElevatorSubsystem
import subsystems.VisionSubsystem
import subsystems.HangSubsystem
import subsystems.LEDSubsytem 

# Commands
from commands.IntakeCommands import IntakeCommand, OutakeCommand, IntakeStop, AutoIntakeCommand, AutoOuttakeCommand
from commands.WristCommands import wristWithJoystick, WristL2, WristL3, WristL4, WristHome, CoralMode, AlgaeMode, WristStation, WristGroundIntake
from commands.WristCommands import CoralL2, CoralL3, CoralL4, AutoWristBarge, AutoWristHome, AutoWristHumanPlayer, AutoWristProcessor, AlgaeL2, AlgaeL3   # Auto
from commands.ElevatorCommands import ElevatorWithJoysticks, ElevatorL2, ElevatorL3, ElevatorL4, ElevatorHome, ElevatorToStation
from commands.ElevatorCommands import AutoElevatorL2, AutoElevatorL3, AutoElevatorL4, AutoElevatorHome, AutoElevatorHumanStation     # Auto
from commands.HangCommands import hangBackwards, hangForward, hangStop
from commands.LEDCommands import SetLEDColorCommand

from commands.DrivetrainCommands import driveWithJoystickCommand
from pathplannerlib.auto import AutoBuilder, PathPlannerAuto, NamedCommands
from pathplannerlib.path import PathPlannerPath

import logging
logger = logging.getLogger("RobotContainer")

class RobotContainer:
    """
    This example robot container should serve as a demonstration for how to
    implement swervepy on your robot.  You should not need to edit much of the
    code in this module to get a test working.  Instead, edit the values and
    class choices in constants.py.
    """

    def __init__(self):
        logger.info("Creating robot container")
        
        # Subsytems
        self.visionSub = subsystems.VisionSubsystem.visionSubsystem()
        self.Intakesub = subsystems.IntakeSubsystem.IntakeSubsystemClass()
        self.wristsub = subsystems.WristSubsystem.WristSubsystemClass()
        self.elevatorsub = subsystems.ElevatorSubsystem.ElevatorSubsystemClass()
        self.drivetrainSub = subsystems.DrivetrainSubsystem.drivetrainSubsystemClass()
        self.hangSub = subsystems.HangSubsystem.HangSubsystem()
        self.ledsub = subsystems.LEDSubsytem.LED_5v_Subsystem(pwm_port = ELEC.pwm_port, length = ELEC.LED_length)
        
        # Controllers
        self.DriverController = commands2.button.CommandXboxController(OP.driver_controller)
        self.OperatorController = commands2.button.CommandXboxController(OP.operator_controller)
        
        #Command groups
        self.teleopL2 = commands2.ParallelCommandGroup(WristL2(self.wristsub), ElevatorL2(self.elevatorsub))
        self.teleopL3 = commands2.ParallelCommandGroup(WristL3(self.wristsub), ElevatorL3(self.elevatorsub, self.wristsub))
        self.teleopL4 = commands2.ParallelCommandGroup(WristL4(self.wristsub), ElevatorL4(self.elevatorsub))
        self.teleopGroundIntake = commands2.ParallelCommandGroup(WristGroundIntake(self.wristsub), ElevatorHome(self.elevatorsub))
        self.teleopStation = commands2.ParallelCommandGroup(WristStation(self.wristsub), ElevatorToStation(self.elevatorsub, self.wristsub))
        self.teleopHome = commands2.ParallelCommandGroup(WristHome(self.wristsub), ElevatorHome(self.elevatorsub))
        
        # self.teleopBarge = commands2.ParallelCommandGroup(WristBarge(self.wristsub), ElevatorL4(self.elevatorsub))
        # self.teleopProcessor = commands2.ParallelCommandGroup(WristProcessor(self.wristsub), ElevatorHome(self.elevatorsub))

        
        #Auto command groups
        #  ------------------------ Coral -----------------------------------
        self.coralL2 = commands2.ParallelCommandGroup(CoralL2(self.wristsub), AutoElevatorL2(self.elevatorsub))
        self.coralL3 = commands2.ParallelCommandGroup(CoralL3(self.wristsub), AutoElevatorL3(self.elevatorsub))
        self.coralL4 = commands2.ParallelCommandGroup(CoralL4(self.wristsub), AutoElevatorL4(self.elevatorsub))
        self.autoHumanPlayer = commands2.ParallelCommandGroup(AutoWristHumanPlayer(self.wristsub), AutoElevatorHumanStation(self.elevatorsub))
        
        # -------------------------- Algae ----------------------------------
        self.algaeL2 = commands2.ParallelCommandGroup(AlgaeL2(self.wristsub), AutoElevatorL2(self.elevatorsub))
        self.algaeL3 = commands2.ParallelCommandGroup(AlgaeL3(self.wristsub), AutoElevatorL3(self.elevatorsub))
        self.AutoBarge = commands2.ParallelCommandGroup(AutoWristBarge(self.wristsub), AutoElevatorL4(self.elevatorsub))
        self.AutoProcessor = commands2.ParallelCommandGroup(AutoWristProcessor(self.wristsub), AutoElevatorHome(self.elevatorsub))
        
        # -------------------------- Home -----------------------------------
        self.autoHome = commands2.ParallelCommandGroup(AutoWristHome(self.wristsub), AutoElevatorHome(self.elevatorsub))
        
        
        #Path planner commands
        NamedCommands.registerCommand("autoL2", self.coralL2)
        NamedCommands.registerCommand("autoL3", self.coralL3)
        NamedCommands.registerCommand("autoL4", self.coralL4)
        NamedCommands.registerCommand("autoBarge", self.AutoBarge)
        NamedCommands.registerCommand("autoHome", self.autoHome)
        NamedCommands.registerCommand("autoIntake", AutoIntakeCommand(self.Intakesub))
        NamedCommands.registerCommand("autoOuttake", AutoOuttakeCommand(self.Intakesub))
        
        # Configure Bindings
        self.configureButtonBindings()
        self.autoChooser = AutoBuilder.buildAutoChooser("MidAutoDriveBack")
        SmartDashboard.putData("Auto Chooser", self.autoChooser)
        logger.info("Robot container created")
        self.autoChooser.addOption("LeftAutoDriveBack", PathPlannerAuto("LeftAutoDriveBack"))
        self.autoChooser.addOption("RightAutoDriveBack", PathPlannerAuto("RightAutoDriveBack"))
        self.autoChooser.addOption("LeftAuto", PathPlannerAuto("LeftAuto"))
        self.autoChooser.addOption("RightAuto", PathPlannerAuto("RightAuto"))
        self.autoChooser.addOption("MidOneL4Coral", PathPlannerAuto("MidOneL4Coral"))
        self.autoChooser.addOption("MidOneL4CoralThenBarge", PathPlannerAuto("MidOneL4CoralThenBarge"))
    
    def get_autonomous_command(self):
        # return self.autoChooser.getSelected()

    # Create a path following command using AutoBuilder. This will also trigger event markers.
        return self.autoChooser.getSelected()

    def configureButtonBindings(self):
        pass
        
        # Default Commands
        # self.elevatorsub.setDefaultCommand(ElevatorWithJoysticks(self.elevatorsub))
        # self.wristsub.setDefaultCommand(wristWithJoystick(self.wristsub))
        self.drivetrainSub.setDefaultCommand(driveWithJoystickCommand(self.drivetrainSub, self.visionSub)) # Additional Buttons used: A
        
        # # Intake Intake Commands
        self.DriverController.leftBumper().onTrue(IntakeCommand(self.Intakesub))
        self.DriverController.leftBumper().whileFalse(IntakeStop(self.Intakesub, self.wristsub))
        self.DriverController.rightBumper().onTrue(OutakeCommand(self.Intakesub))
        self.DriverController.rightBumper().whileFalse(IntakeStop(self.Intakesub, self.wristsub))
        
        # # Hang Commands
        self.DriverController.povLeft().whileTrue(hangBackwards(self.hangSub))
        self.DriverController.povLeft().whileFalse(hangStop(self.hangSub))
        self.DriverController.povRight().whileTrue(hangForward(self.hangSub))
        self.DriverController.povRight().whileFalse(hangStop(self.hangSub))
        
        # # Elevator and Wrist Teleop PID Commands (Considering making it to "on true" to only have to press once)
        self.DriverController.a().whileTrue(self.teleopL2) # Alge L2 & coral L2
        self.DriverController.x().whileTrue(self.teleopL3) # Alge L3 & coral L3
        self.DriverController.y().whileTrue(self.teleopL4) # Barge & coral L4
        self.DriverController.b().whileTrue(self.teleopStation) # Human Player & Processor
        self.DriverController.povDown().whileTrue(self.teleopHome) # Home robot
        self.DriverController.povUp().whileTrue(self.teleopGroundIntake) # Home robot
        
        # Elevator PID Commands
        # self.OperatorController.a().whileTrue(ElevatorL2(self.elevatorsub))
        # self.OperatorController.x().whileTrue(ElevatorL3(self.elevatorsub))
        # self.OperatorController.y().whileTrue(ElevatorL4(self.elevatorsub))
        # self.OperatorController.b().whileTrue(ElevatorHome(self.elevatorsub))
        
        # Intake Wrist PID Commands
        # self.OperatorController.a().whileTrue(WristL2(self.wristsub)) # Considering making it to "on true" to only have to press once
        # self.OperatorController.x().whileTrue(WristL3(self.wristsub))
        # self.OperatorController.y().whileTrue(WristL4(self.wristsub))
        # self.OperatorController.b().whileTrue(WristHome(self.wristsub))
        
        # Change target mode for wrist
        self.DriverController.start().onTrue(CoralMode(self.wristsub, self.ledsub))
        self.DriverController.button(7).onTrue(AlgaeMode(self.wristsub, self.ledsub))
        
        # # LEDS
        # self.OperatorController.button(7).onTrue(SetLEDColorCommand(self.ledsub, (0, 255, 255)))  # cyan
        # self.OperatorController.start().onTrue(SetLEDColorCommand(self.ledsub, (255, 255, 255)))  # white
        # self.OperatorController.povDown().onTrue(SetLEDColorCommand(self.ledsub, (0, 0, 0)))  # Off