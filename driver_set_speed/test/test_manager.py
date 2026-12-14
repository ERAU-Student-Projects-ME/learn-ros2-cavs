from driver_set_speed.manager import SetSpeedManager


def test_initial_set_speed():
    set_speed_manager = SetSpeedManager()
    assert set_speed_manager.speed_mph == 0
