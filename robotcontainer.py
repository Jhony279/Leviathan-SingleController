import wpilib
import wpimath.controller

import commands2
import commands2.cmd
import commands2.button

# Import Constants
import constants
from constants import OP

# Import Subsystems
import subsystems.AlgaeSubsystem
# import subsystems.photonVisionSubsystem

# Import Commands
from commands.AlgaeCommands import AlgaeIntakeCommand, AlgaeOutakeCommand, AlgaeStop, AlgaeWithTriggers, AlgaeWristsForward, AlgaeWristsBackwards, AlgaeWristsStop
# from commands.visionCommand import displayingData, displaySeenAprilTags


class RobotContainer:
    """
    This class is where the bulk of the robot should be declared.  Since
    Command-based is a "declarative" paradigm, very little robot logic should
    actually be handled in the :class:`.Robot` periodic methods (other than
    the scheduler calls). Instead, the structure of the robot (including
    subsystems, commands, and button mappings) should be declared here.
    """

    def __init__(self):
        """
        The container for the robot. Contains subsystems, user controls,
        and commands.
        """
        # Define the robot's subsystems
        self.algaesub = subsystems.AlgaeSubsystem.AlgaeSubsystemClass()
        # self.visionSubsystem = subsystems.photonVisionSubsystem.visionSubsystem()

        # Assign the driver's controller
        self.DriverController = commands2.button.CommandXboxController(OP.driver_joystick_port)
        self.OperatorController = commands2.button.CommandXboxController(OP.operator_joystick_port)


        # Configure the button bindings
        self.configureButtonBindings()


    def configureButtonBindings(self):
        """
        Use this method to define your button->command mappings. Buttons can
        be created via the button factories on
        commands2.button.CommandGenericHID or one of its subclasses
        (commands2.button.CommandJoystick or
        command2.button.CommandXboxController).
        """
        
        
        # self.algaesub.setDefaultCommand(AlgaeWithTriggers(self.algaesub))
        
        self.OperatorController.x().whileTrue(AlgaeIntakeCommand(self.algaesub))
        self.OperatorController.x().whileFalse(AlgaeStop(self.algaesub))
        
        
        self.OperatorController.y().whileTrue(AlgaeOutakeCommand(self.algaesub))
        self.OperatorController.y().whileFalse(AlgaeStop(self.algaesub))
        
        self.OperatorController.a().whileTrue(AlgaeWristsForward(self.algaesub))
        self.OperatorController.a().whileFalse(AlgaeWristsStop(self.algaesub))
        
        
        self.OperatorController.b().whileTrue(AlgaeWristsBackwards(self.algaesub))
        self.OperatorController.b().whileFalse(AlgaeWristsStop(self.algaesub))
        
        # self.OperatorController.a().whileTrue(displayingData(self.visionSunsystem))
        # self.OperatorController.b().whileTrue(displaySeenAprilTags(self.visionSunsystem))

    def getAutonomousCommand(self):
        return None