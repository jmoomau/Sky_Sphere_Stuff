from CompileTimeLapse import Date
import cv2 as cv
import os
import pytest

def test_get_timelapse():
    date = Date("Test_Images")
    actual_name = date.save_file
    expected_name = os.path.join(
        "Test_Images",
        "skysphere_2026-10-14T04-11-48_to_skysphere_2026-10-14T06-05-22.mp4"
    )
    assert expected_name == actual_name
    assert not os.path.exists(date.save_file)

    date.get_timelapse()

    assert os.path.exists(date.save_file)
    assert date.save_file.endswith('.mp4')

    video = cv.VideoCapture(date.save_file)
    assert video.isOpened()
    assert video.get(cv.CAP_PROP_FRAME_COUNT) > 0
    video.release()