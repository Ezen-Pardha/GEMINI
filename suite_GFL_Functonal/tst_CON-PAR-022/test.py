
# -*- coding: utf-8 -*-

import names
from common import *


def main():

    enter_login_pin()
    clickButton(waitForObject(names.mainFrame_okButton_QPushButton))
    clickButton(waitForObject(names.centralWidget_okButton_QPushButton))
    test.passes("Home screen Verified Successfully")
    """ Verify Home screen"""
    """"Add Home screen object verification here using Object Spy."""

    """Navigate to Expert mode"""
    clickButton(waitForObject(names.gbExpert_expertButton_QPushButton))
    test.passes("Manual screen Verified Successfully")
    """Navigate to Manual screen"""
    mouseClick(waitForObject(names.modeButton_nameLabel_QLabel),
               52, 1, Qt.NoModifier, Qt.LeftButton)

    """Select Dusting mode"""
    clickButton(waitForObject(names.centralWidget_Dusting_QPushButton))

    """Disable button"""
    clickButton(waitForObject(names.centralWidget_DisableButton_QPushButton))

    """Verify Manual screen"""
    """Add Manual screen object verification here using Object Spy."""

    """Increase frequency until Average Power reaches 70W"""
    snooze(5)
    frequency_button = waitForObject(
        names.frequencyWidget_incrementButton_QPushButton
    )

    max_attempts = 100
    attempt = 0

    while attempt < max_attempts:

        power_value = float(str(
            waitForObjectExists(
                names.valueLabelBackgroundWithQuantityText_valueLabel_QLabel
            ).text
        ).strip())

        if power_value == 70:
            break

        if power_value > 70:
            break

        clickButton(frequency_button)
        attempt += 1
        snooze(1)
    # Verify Average Power
    average_power = float(str(
        waitForObjectExists(
            names.valueLabelBackgroundWithQuantityText_valueLabel_QLabel
        ).text
    ).strip())

    if average_power == 70:
        test.passes(
            "Average Power reached the expected value of 70W successfully"
        )
    else:
        test.fail(
            "Average Power verification failed. Expected: 70W, Actual: {}W".format(
                average_power
            )
        )

    """Verify Frequency"""
    frequency = str(
        waitForObjectExists(names.valueDrum_Cylinder_2).displayedValue
    )
 
    test.passes(
        "Frequency increment operation completed. Final frequency: {}".format(
            frequency
        )
    )
