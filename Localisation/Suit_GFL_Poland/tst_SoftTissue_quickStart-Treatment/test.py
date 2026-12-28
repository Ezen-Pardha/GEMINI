
# -*- coding: utf-8 -*-

import names
import openpyxl
import re
import os

TESTCASE_DIR = os.path.dirname(os.path.abspath(__file__))

EXCEL_PATH = os.path.abspath(
    os.path.join(
        TESTCASE_DIR,
        "..",
        "shared",
        "testdata",
        "Gemini Split strings.xlsx"
    )
)

WORKSHEET_NAME = "Treatment Modes"

ENGLISH_COLUMN_INDEX = 1
POLAND_COLUMN_INDEX = 18

def normalize(text):

    if text is None:
        return ""

    text = str(text)

    text = re.sub(
        r"<br\s*/?>",
        " ",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(r"<[^>]+>", " ", text)

    text = text.replace("\xa0", " ")

    text = " ".join(text.split())

    text = re.sub(r"\s*<\s*", "<", text)
    text = re.sub(r"\s*>\s*", ">", text)

    return text.strip().casefold()


def get_object_text(obj):

    try:
        if not obj.visible:
            return ""
    except Exception:
        pass

    try:

        text = str(obj.text).strip()

        if text:

            text = re.sub(
                r"<br\s*/?>",
                " ",
                text,
                flags=re.IGNORECASE
            )

            text = re.sub(r"<[^>]+>", " ", text)

            return " ".join(text.split()).strip()

    except Exception:
        pass

    return ""




def get_screen_candidates(obj):

    candidates = []

    own_text = get_object_text(obj)

    if own_text:
        candidates.append(own_text)

    try:
        children = object.children(obj)
    except Exception:
        children = []

    for child in children:

        child_text = get_object_text(child)

        if child_text:
            candidates.append(child_text)

        candidates.extend(
            get_screen_candidates(child)
        )

    return candidates


def is_dynamic_value(text):

    text = str(text).strip()


    if re.match(
        r"^\d+(?:[.,]\d+)?\s*"
        r"(?:J|Hz|W|μm|µm|mm|cm|s|min)$",
        text,
        re.IGNORECASE
    ):
        return True


    if re.match(
        r"^\d+\s*min\s*\d+\s*s$",
        text,
        re.IGNORECASE
    ):
        return True

   

    if not re.search(
        r"[^\W\d_]",
        text,
        re.UNICODE
    ):
        return True

    return False


def main():


    sendEvent(
        "QMoveEvent",
        waitForObject(names.o_ScreenSwitcher),
        28, 208, 534, 218
    )

    for i in range(4):

        clickButton(
            waitForObject(
                names.numpad_pushButton_8_NumpadButton
            )
        )

    clickButton(
        waitForObject(
            names.mainFrame_okButton_QPushButton
        )
    )


    clickButton(
        waitForObject(
            names.homeScreen_settingsButton_QPushButton
        )
    )

    clickTab(
        waitForObject(
            names.settingsScreen_tbSystemInfo_TabWidget
        ),
        "INFO"
    )

    clickButton(
        waitForObject(
            names.gbSystemInformation_pbLanguageSettingsUpdate_QPushButton
        )
    )

    clickButton(
        waitForObject(
            names.languagesFrame_pbPoland_QPushButton
        )
    )

    clickButton(
        waitForObject(
            names.buttonsFrame_acceptButton_QPushButton
        )
    )

    clickButton(
        waitForObject(
            names.settingsScreen_pbBack_QPushButton
        )
    )

    # ==============================================
    # OPEN SOFT TISSUE QUICK START
    # ==============================================

    clickButton(
        waitForObject(
            names.homeScreen_pbSoftTissueQuickStart_QToolButton
        )
    )

    mouseClick(
        waitForObjectItem(
            names.tabLeftMainPresets_leftPresetsView_PresetListView,
            "_1", 44166
        ),
        467, 28,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObjectItem(
            names.tabRightMainPresets_rightPresetsView_PresetListView,
            "_1"
        ),
        121, 80,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(
        waitForObject(
            names.quickStartScreen_pbContinue_QPushButton
        )
    )

    mouseClick(
        waitForObject(
            names.recommendedFiberWarningDialog_mainFrame_QFrame
        ),
        539, 43,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(
        waitForObject(
            names.mainFrame_okButton_QPushButton_2
        )
    )

    mouseClick(
        waitForObject(
            names.leftPedalWidget_wdPresetTabs_TabWidget
        ),
        497, 44,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(
            names.rightPedalWidget_wdPresetTabs_TabWidget
        ),
        98, 44,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObject(
            names.treatmentScreen_bottomBar_QFrame
        ),
        890, 65,
        Qt.NoModifier,
        Qt.LeftButton
    )

    snooze(1)

  
    try:

        if not os.path.exists(EXCEL_PATH):

            test.fail(
                "FAIL: Excel file not found: " + EXCEL_PATH
            )
            return

        workbook = openpyxl.load_workbook(
            EXCEL_PATH,
            data_only=True,
            read_only=True
        )

        if WORKSHEET_NAME not in workbook.sheetnames:

            test.fail(
                "FAIL: Treatment Modes worksheet not found in Excel"
            )

            workbook.close()
            return

        sheet = workbook[WORKSHEET_NAME]

    except Exception as error:

        test.fail(
            "FAIL: Unable to load Excel: " + str(error)
        )
        return

    # ==============================================
    # LOAD POLAND STRINGS FROM EXCEL
    # ==============================================

    excel_strings = {}

    try:

        for row in sheet.iter_rows(
            min_row=2,
            values_only=True
        ):

            required_index = max(
                ENGLISH_COLUMN_INDEX,
                POLAND_COLUMN_INDEX
            )

            if len(row) <= required_index:
                continue

            english = row[ENGLISH_COLUMN_INDEX]
            polish = row[POLAND_COLUMN_INDEX]

            if english is None or polish is None:
                continue

            english = str(english).strip()
            polish = str(polish).strip()

            normalized_polish = normalize(polish)

            if english and normalized_polish:

                excel_strings.setdefault(
                    normalized_polish,
                    {
                        "english": english,
                        "polish": polish
                    }
                )

        workbook.close()

    except Exception as error:

        workbook.close()

        test.fail(
            "FAIL: Error reading Excel translations: "
            + str(error)
        )
        return

    if not excel_strings:

        test.fail(
            "FAIL: No Poland translations loaded from Excel. "
            "Check the configured Excel column."
        )
        return

    test.log(
        "INFO: Poland translations loaded from Excel: "
        + str(len(excel_strings))
    )

    try:

        screen = waitForObject(
            names.treatmentScreen_bottomBar_QFrame
        )

        candidates = get_screen_candidates(screen)

        try:

            parent = object.parent(screen)

            candidates.extend(
                get_screen_candidates(parent)
            )

        except Exception:
            pass

    except Exception as error:

        test.fail(
            "FAIL: Unable to collect Treatment screen strings: "
            + str(error)
        )
        return


    recorded_objects = [

        names.leftPedalWidget_wdPresetTabs_TabWidget,

        names.rightPedalWidget_wdPresetTabs_TabWidget,

        names.treatmentScreen_bottomBar_QFrame

    ]

    for object_name in recorded_objects:

        try:

            obj = waitForObject(object_name)

            candidates.extend(
                get_screen_candidates(obj)
            )

        except Exception:
            pass

    # ==============================================
    # NORMALIZE AND REMOVE DUPLICATES
    # ==============================================

    unique_candidates = {}

    for candidate in candidates:

        candidate = str(candidate).strip()

        normalized = normalize(candidate)

        if normalized:

            unique_candidates.setdefault(
                normalized,
                candidate
            )

    test.log(
        "INFO: Total unique screen strings collected: "
        + str(len(unique_candidates))
    )

    # ==============================================
    # MATCH SCREEN STRINGS AGAINST EXCEL
    # ==============================================

    matches = {}

    missing_strings = set()

    ignored_count = 0

    for normalized_candidate, original_candidate in (
        unique_candidates.items()
    ):

        # Ignore dynamic values.

        if is_dynamic_value(original_candidate):

            ignored_count += 1
            continue

        # Match individual screen strings.

        if normalized_candidate in excel_strings:

            data = excel_strings[normalized_candidate]

            matches[normalized_candidate] = data

        else:

            missing_strings.add(original_candidate)

    # ==============================================
    # REPORT MATCHED STRINGS
    # ==============================================

    pass_count = 0

    fail_count = 0

    for key in sorted(matches):

        data = matches[key]

        test.passes(
            "PASS: "
            + data["english"]
            + " -> "
            + data["polish"]
        )

        pass_count += 1

    for missing in sorted(
        missing_strings,
        key=str.casefold
    ):

        test.fail(
            "FAIL: Visible screen string missing from Poland Excel: "
            + missing
        )

        fail_count += 1

    test.log(
        "INFO: Dynamic values ignored: "
        + str(ignored_count)
    )

    test.log(
        "INFO: Matched translations: "
        + str(pass_count)
    )

    test.log(
        "INFO: Missing translations: "
        + str(fail_count)
    )

    if pass_count > 0 and fail_count == 0:

        test.passes(
            "Poland SOFT TISSUE QUICK START "
            "LOCALIZATION VALIDATION PASSED"
            + " | Matched: " + str(pass_count)
            + " | Missing: 0"
            + " | Dynamic values ignored: "
            + str(ignored_count)
        )

    else:

        test.fail(
            "Poland SOFT TISSUE QUICK START "
            "LOCALIZATION VALIDATION FAILED"
            + " | Matched: " + str(pass_count)
            + " | Missing: " + str(fail_count)
            + " | Dynamic values ignored: "
            + str(ignored_count)
        )
