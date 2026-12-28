
# -*- coding: utf-8 -*-

from common import *
import names
import re


# ------------------------------------------------------------
# Treatment Screen Parameter Test
#
# Left pedal:
#   Pulse Energy  : valueDrum_Cylinder
#   Frequency     : valueDrum_Cylinder_2
#
# Right pedal:
#   Pulse Energy  : valueDrum_Cylinder_5
#   Frequency     : valueDrum_Cylinder_4
#
# ------------------------------------------------------------

WAIT_TIME = 10000
MAX_LIMIT_ITERATIONS = 300


# ------------------------------------------------------------
# Common helper functions
# ------------------------------------------------------------

def wait_for_object(real_name, description):
    try:
        return waitForObject(real_name, WAIT_TIME)
    except LookupError:
        test.fail("Object not found: " + description)
        return None


def object_exists(real_name):
    try:
        waitForObject(real_name, WAIT_TIME)
        return True
    except LookupError:
        return False


def click_expert_button():
    """
    Avoid the recorded parent-container hierarchy that caused
    gbExpert_expertButton_QPushButton to fail.

    The LookupError identified the actual Qt object name as
    expertButton and its type as QPushButton.
    """
    try:
        expert_button = waitForObject(
            {"type": "QPushButton", "name": "expertButton"},
            WAIT_TIME
        )
        clickButton(expert_button)
        snooze(1)
        test.log("Expert button clicked")
        return True

    except LookupError:
        test.fail(
            "Expert button not found using Qt object name "
            "'expertButton'. Check the current Object Spy hierarchy."
        )
        return False


def click_value_drum(drum, x, y):
    """
    Preserve the recorded mouse clicks on the displayed
    parameter values before pressing the increment/decrement button.
    """
    obj = wait_for_object(drum, "Parameter value drum")
    if obj is None:
        return False

    mouseClick(obj, x, y, Qt.NoModifier, Qt.LeftButton)
    snooze(0.2)
    return True


def read_numeric_value(real_name):
    """
    Try common Qt/QML properties used by numeric value displays.
    Returns None if the actual numeric property is not exposed.
    """
    obj = wait_for_object(real_name, "Numeric value display")
    if obj is None:
        return None

    properties = (
        "value",
        "text",
        "displayText",
        "currentValue"
    )

    for prop_name in properties:
        value = None

        try:
            value = obj.property(prop_name)
        except Exception:
            try:
                value = getattr(obj, prop_name)
            except Exception:
                value = None

        if value is None:
            continue

        match = re.search(
            r"-?\d+(?:\.\d+)?",
            str(value)
        )

        if match:
            try:
                return float(match.group(0))
            except (TypeError, ValueError):
                pass

    return None


def is_button_enabled(button):
    try:
        return bool(button.enabled)
    except Exception:
        try:
            return bool(button.property("enabled"))
        except Exception:
            return None


def verify_parameter_change(
        description,
        drum,
        drum_x,
        drum_y,
        button_name,
        direction):

    test.log("Verifying " + description + " " + direction)

    button = wait_for_object(button_name, description + " button")
    if button is None:
        return

    # Keep the recorded click on the displayed value.
    if not click_value_drum(drum, drum_x, drum_y):
        return

    before = read_numeric_value(drum)

    clickButton(button)
    snooze(0.5)

    after = read_numeric_value(drum)

    if before is None or after is None:
        test.warning(
            description +
            ": Button was clicked, but the numeric value property "
            "could not be read. Confirm the value property in Object Spy."
        )
        return

    if direction == "increment":
        test.verify(
            after > before,
            description + " increased from " +
            str(before) + " to " + str(after)
        )
    else:
        test.verify(
            after < before,
            description + " decreased from " +
            str(before) + " to " + str(after)
        )


def drive_parameter_to_limit(
        description,
        drum,
        drum_x,
        drum_y,
        button_name,
        direction):

    test.log(
        "Driving " + description + " to " + direction + " limit"
    )

    button = wait_for_object(button_name, description + " button")
    if button is None:
        return

    for count in range(MAX_LIMIT_ITERATIONS):

        enabled = is_button_enabled(button)

        if enabled is None:
            test.warning(
                description +
                ": Unable to read the button enabled property. "
                "Cannot automatically verify the limit."
            )
            return

        if not enabled:
            test.verify(
                True,
                description + " " + direction +
                " button is disabled at the limit"
            )
            return

        # Preserve the value-drum click before every button press.
        if not click_value_drum(drum, drum_x, drum_y):
            return

        clickButton(button)
        snooze(0.1)

    test.fail(
        description + ": Button did not become disabled after " +
        str(MAX_LIMIT_ITERATIONS) + " clicks"
    )


# ------------------------------------------------------------
# Navigation
# ------------------------------------------------------------

def open_treatment_screen_from_home():

    test.log("Opening Treatment screen")

    if not click_expert_button():
        return False

    if not object_exists(
            names.treatmentScreen_leftPedalWidgetBorder_QWidget):
        test.fail("Treatment screen was not displayed")
        return False

    # Recorded preset navigation actions.
    mouseClick(
        waitForObject(names.treatmentScreen_leftPedalWidgetBorder_QWidget),
        633, 265, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.rightPedalWidget_wdPresetTabs_TabWidget),
        9, 39, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.leftPedalWidget_wdPresetTabs_TabWidget),
        179, 33, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    test.verify(
        object_exists(
            names.treatmentScreen_leftPedalWidgetBorder_QWidget
        ),
        "Treatment screen displayed"
    )

    return True


def return_to_home_screen():

    test.log("Clicking Home button")

    clickButton(
        waitForObject(names.buttonsBar_homeButton_QPushButton)
    )

    snooze(1)

    test.verify(
        object_exists(names.homeScreen_HomeScreen),
        "Home screen displayed after clicking Home"
    )


# ------------------------------------------------------------
# Test 1: Navigate to Treatment screen and return Home
# ------------------------------------------------------------

def test_01_home_navigation():

    test.log("TEST 1: Treatment screen Home navigation")

    if not open_treatment_screen_from_home():
        return

    return_to_home_screen()

    # Retain the recorded Home screen click.
    mouseClick(
        waitForObject(names.homeScreen_HomeScreen),
        637, 178, Qt.NoModifier, Qt.LeftButton
    )

    snooze(1)

    test.verify(
        object_exists(names.homeScreen_HomeScreen),
        "Home screen remains displayed"
    )


# ------------------------------------------------------------
# Test 2: Save popup
# ------------------------------------------------------------

def test_02_save_popup():

    test.log("TEST 2: Verify Save popup")

    if not click_expert_button():
        return

    save_button = wait_for_object(
        names.pulseModeWidget_saveButton_QPushButton_4,
        "Save button"
    )

    if save_button is None:
        return

    clickButton(save_button)
    snooze(1)

    test.verify(
        object_exists(names.centralWidget_pbClose_QPushButton),
        "Save popup displayed"
    )

    if object_exists(names.centralWidget_pbClose_QPushButton):
        clickButton(
            waitForObject(names.centralWidget_pbClose_QPushButton)
        )
        snooze(0.5)

        test.log("Save popup closed")


# ------------------------------------------------------------
# Test 3: Increase left and right pedal pulse energy
# ------------------------------------------------------------

def test_03_increase_pulse_energy():

    test.log("TEST 3: Increase pulse energy")

    verify_parameter_change(
        "Left pedal pulse energy",
        names.valueDrum_Cylinder,
        115, 30,
        names.pulseEnergyWidget_incrementButton_QPushButton,
        "increment"
    )

    verify_parameter_change(
        "Right pedal pulse energy",
        names.valueDrum_Cylinder_5,
        136, 30,
        names.pulseEnergyWidget_incrementButton_QPushButton_2,
        "increment"
    )


# ------------------------------------------------------------
# Test 4: Decrease left and right pedal pulse energy
# ------------------------------------------------------------

def test_04_decrease_pulse_energy():

    test.log("TEST 4: Decrease pulse energy")

    verify_parameter_change(
        "Left pedal pulse energy",
        names.valueDrum_Cylinder,
        136, 25,
        names.pulseEnergyWidget_decrementButton_QPushButton,
        "decrement"
    )

    verify_parameter_change(
        "Right pedal pulse energy",
        names.valueDrum_Cylinder_5,
        137, 39,
        names.pulseEnergyWidget_decrementButton_QPushButton_2,
        "decrement"
    )


# ------------------------------------------------------------
# Test 5: Increase left and right pedal frequency
# ------------------------------------------------------------

def test_05_increase_frequency():

    test.log("TEST 5: Increase frequency")

    verify_parameter_change(
        "Left pedal frequency",
        names.valueDrum_Cylinder_2,
        125, 26,
        names.frequencyWidget_incrementButton_QPushButton,
        "increment"
    )

    verify_parameter_change(
        "Right pedal frequency",
        names.valueDrum_Cylinder_4,
        119, 48,
        names.frequencyWidget_incrementButton_QPushButton_2,
        "increment"
    )


# ------------------------------------------------------------
# Test 6: Decrease left and right pedal frequency
# ------------------------------------------------------------

def test_06_decrease_frequency():

    test.log("TEST 6: Decrease frequency")

    verify_parameter_change(
        "Left pedal frequency",
        names.valueDrum_Cylinder_2,
        129, 40,
        names.frequencyWidget_decrementButton_QPushButton,
        "decrement"
    )

    verify_parameter_change(
        "Right pedal frequency",
        names.valueDrum_Cylinder_4,
        132, 27,
        names.frequencyWidget_decrementButton_QPushButton_2,
        "decrement"
    )


# ------------------------------------------------------------
# Test 7: Verify maximum and minimum limits
# ------------------------------------------------------------

def test_07_parameter_limits():

    test.log("TEST 7: Verify parameter maximum and minimum limits")

    parameters = [
        (
            "Left pulse energy",
            names.valueDrum_Cylinder,
            125, 32,
            names.pulseEnergyWidget_incrementButton_QPushButton,
            names.pulseEnergyWidget_decrementButton_QPushButton
        ),
        (
            "Right pulse energy",
            names.valueDrum_Cylinder_5,
            127, 34,
            names.pulseEnergyWidget_incrementButton_QPushButton_2,
            names.pulseEnergyWidget_decrementButton_QPushButton_2
        ),
        (
            "Left frequency",
            names.valueDrum_Cylinder_2,
            126, 36,
            names.frequencyWidget_incrementButton_QPushButton,
            names.frequencyWidget_decrementButton_QPushButton
        ),
        (
            "Right frequency",
            names.valueDrum_Cylinder_4,
            130, 33,
            names.frequencyWidget_incrementButton_QPushButton_2,
            names.frequencyWidget_decrementButton_QPushButton_2
        )
    ]

    for item in parameters:

        description = item[0]
        drum = item[1]
        x = item[2]
        y = item[3]
        increment_button = item[4]
        decrement_button = item[5]

        # Increase until maximum is reached.
        drive_parameter_to_limit(
            description,
            drum, x, y,
            increment_button,
            "maximum"
        )

        # Decrease until minimum is reached.
        drive_parameter_to_limit(
            description,
            drum, x, y,
            decrement_button,
            "minimum"
        )


# ------------------------------------------------------------
# Aiming beam selection
# ------------------------------------------------------------

def select_aiming_beam_mode(mode):

    test.log("Selecting aiming beam mode: " + mode)

    clickButton(
        waitForObject(
            names.bottomBar_aimingBeamButton_AimingBeamModeButton
        )
    )

    if mode == "glowing":
        clickButton(
            waitForObject(
                names.frame_glowingModeButton_AimingBeamModeButton
            )
        )

    elif mode == "disabled":
        clickButton(
            waitForObject(
                names.frame_disabledModeButton_AimingBeamModeButton
            )
        )

    else:
        test.fail("Unknown aiming beam mode: " + mode)
        return

    clickButton(
        waitForObject(
            names.buttonsFrame_acceptButton_QPushButton_5
        )
    )

    snooze(0.5)


# ------------------------------------------------------------
# Test 8: Ready and Standby state with aiming beam
# ------------------------------------------------------------

def test_08_ready_standby():

    test.log("TEST 8: Ready and Standby state")

    clickButton(
        waitForObject(names.stateSwitch_readyButton_QPushButton)
    )

    snooze(1)

    test.ocrTextPresent("READY")
    test.log("Ready state selected")

    select_aiming_beam_mode("glowing")
    test.log("Aiming beam glowing mode selected")

    clickButton(
        waitForObject(names.stateSwitch_standbyButton_QPushButton)
    )

    snooze(1)

    test.ocrTextPresent("STANDBY")
    test.log("Standby state selected")

    select_aiming_beam_mode("disabled")
    test.log("Aiming beam disabled mode selected")


# ------------------------------------------------------------
# Test 9: Ready state with aiming beam enabled
# ------------------------------------------------------------

def test_09_ready_state():

    test.log("TEST 9: Verify Ready state")

    clickButton(
        waitForObject(names.stateSwitch_readyButton_QPushButton)
    )

    snooze(1)

    test.ocrTextPresent("READY")
    test.log("Ready state verified")

    select_aiming_beam_mode("glowing")
    test.log("Aiming beam glowing mode selected")


# ------------------------------------------------------------
# Main
# ------------------------------------------------------------

def main():

    test.log("Starting Treatment Screen Parameter Tests")

    enter_login_pin()
    snooze(1)

    if not object_exists(names.homeScreen_HomeScreen):
        test.fail("Home screen not displayed after login")
        return

    test.log("Login completed")

    # Test 1
    test_01_home_navigation()

    # Navigate back to Treatment screen for remaining tests.
    if not open_treatment_screen_from_home():
        return

    # Test 2
    test_02_save_popup()

    # Tests 3 to 7
    test_03_increase_pulse_energy()
    test_04_decrease_pulse_energy()
    test_05_increase_frequency()
    test_06_decrease_frequency()
    test_07_parameter_limits()

    # Tests 8 and 9
    test_08_ready_standby()
    test_09_ready_state()

    test.log("Treatment Screen Parameter Tests completed")
