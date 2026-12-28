
# -*- coding: utf-8 -*-

from common import *
import names


def get_left_average_power_value():
    """
    Get the left pedal Average Power value label
    using its unique parent object to avoid the
    duplicate object name in names.py.
    """

    left_average_power_value = waitForObject({
        "container": names.averagePowerWidget_valueLabelBackgroundWithQuantityText_QuantityLabel,
        "name": "valueLabel",
        "type": "QLabel",
        "visible": 1
    })

    return left_average_power_value


def log_average_power_values():
    """
    Read and log the displayed Average Power values
    for the left and right pedals.
    """

   
    left_power_label = get_left_average_power_value()

    left_power = str(left_power_label.text)

    test.log(
        "Left Pedal Average Power: " + left_power
    )


    right_power_label = waitForObject(
        names.valueLabelBackgroundWithQuantityText_valueLabel_QLabel_2
    )

    right_power = str(right_power_label.text)

    test.log(
        "Right Pedal Average Power: " + right_power
    )


def main():

    enter_login_pin()

   

    expert_button = waitForObject(
        names.gbExpert_expertButton_QPushButton
    )

    clickButton(expert_button)

    test.log("Expert Mode opened successfully")


    average_power_label = waitForObject(
        names.averagePowerWidget_nameLabel_QLabel
    )

    test.verify(
        average_power_label.visible,
        "Left pedal Average Power adjustment area is visible"
    )

    mouseClick(
        average_power_label,
        130, 41,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Left Average Power adjustment area selected")


    left_power_display = get_left_average_power_value()

    test.verify(
        left_power_display.visible,
        "Left Average Power displayed value is visible"
    )

    test.log(
        "Left Average Power before adjustment: " +
        str(left_power_display.text)
    )

   
    average_power_progress = waitForObject(
        names.progressFrame_valueProgress_QProgressBar
    )

    test.verify(
        average_power_progress.visible,
        "Left Average Power progress bar is visible"
    )

    mouseClick(
        average_power_progress,
        192, 4,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Left Average Power progress area clicked")

   

    pulse_energy_drum = waitForObject(
        names.valueDrum_Cylinder
    )

    mouseClick(
        pulse_energy_drum,
        112, 28,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(
        waitForObject(
            names.pulseEnergyWidget_decrementButton_QPushButton
        )
    )

    test.log("Pulse Energy decrement button clicked")

    

    frequency_drum = waitForObject(
        names.valueDrum_Cylinder_2
    )

    mouseClick(
        frequency_drum,
        135, 29,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Frequency drum clicked")

   
    pulse_energy_slider = waitForObject(
        names.indexPicker_valuePicker_IntervalSlider_6
    )

    mouseClick(
        pulse_energy_slider,
        251, 22,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        pulse_energy_slider,
        87, 21,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Pulse Energy slider adjustment completed")

    
    frequency_slider = waitForObject(
        names.indexPicker_valuePicker_IntervalSlider_7
    )

    mouseClick(
        frequency_slider,
        66, 21,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Frequency slider adjustment completed")

    # --------------------------------------------------
    # 9. Log actual Average Power values
    # --------------------------------------------------

    log_average_power_values()

    # --------------------------------------------------
    # 10. Verify Right Average Power adjustment area
    # --------------------------------------------------

    second_adjustment_area = waitForObject(
        names.averagePowerWidget_nameLabel_QLabel_2
    )

    test.verify(
        second_adjustment_area.visible,
        "Right pedal Average Power adjustment area is visible"
    )

    mouseClick(
        second_adjustment_area,
        128, 30,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Right Average Power area verified")

    # --------------------------------------------------
    # 11. Verify Peak Power adjustment
    # --------------------------------------------------

    peak_power_button = waitForObject(
        names.peakPowerButton_iconLabel_QLabel_2
    )

    test.verify(
        peak_power_button.visible,
        "Peak Power adjustment control is visible"
    )

    mouseClick(
        peak_power_button,
        9, 35,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Peak Power adjustment control clicked")

    peak_power_setting = waitForObject(
        names.centralWidget_pw250_QPushButton_2
    )

    test.verify(
        peak_power_setting.visible,
        "250W Peak Power option is displayed"
    )

    clickButton(peak_power_setting)

    test.log("250W Peak Power option selected")

  
    pulse_mode_button = waitForObject(
        names.modeButton_nameLabel_QLabel
    )

    test.verify(
        pulse_mode_button.visible,
        "Pulse Mode button is visible"
    )

    mouseClick(
        pulse_mode_button,
        84, 26,
        Qt.NoModifier,
        Qt.LeftButton
    )

    test.log("Pulse Mode button clicked")

    cw_option = waitForObject(
        names.centralWidget_CW_QPushButton_2
    )

    test.verify(
        cw_option.visible,
        "CW Pulse Mode option is displayed"
    )

    clickButton(cw_option)

    test.log("CW Pulse Mode option selected")

   

    test.log(
        "CW Pulse Mode selection completed successfully"
    )

    test.log(
        "Average Power, Peak Power and Pulse Mode verification sequence completed"
    )
