from driver_set_speed.manager import SetSpeedManager
import pytest


@pytest.fixture
def set_speed_manager():
    return SetSpeedManager()


def test_initial_set_speed(set_speed_manager):
    assert set_speed_manager.speed_mph == 0


@pytest.mark.parametrize(
    'speed, expected',
    [
        pytest.param(-5, 0, id='below-minimum'),
        pytest.param(0, 0, id='minimum'),
        pytest.param(15, 15, id='normal'),
        pytest.param(65, 65, id='maximum'),
        pytest.param(70, 65, id='above-maximum'),
    ],
)
def test_speed_setting(set_speed_manager, speed, expected):
    set_speed_manager.update_speed(speed)
    assert set_speed_manager.speed_mph == expected


@pytest.mark.parametrize(
        'speed, expected',
        [
            pytest.param(15, 20, id='normal'),
            pytest.param(60, 65, id='maxiumum'),
            pytest.param(65, 65, id='above-maximum')
        ]
)
def test_speed_increment(set_speed_manager, speed, expected):
    set_speed_manager.update_speed(speed)
    set_speed_manager.increment_speed()
    assert set_speed_manager.speed_mph == expected


@pytest.mark.parametrize(
        'speed, expected',
        [
            pytest.param(15, 10, id='normal'),
            pytest.param(5, 0, id='minimum'),
            pytest.param(0, 0, id='below-minimum')
        ]
)
def test_speed_decrement(set_speed_manager, speed, expected):
    set_speed_manager.update_speed(speed)
    set_speed_manager.decrement_speed()
    assert set_speed_manager.speed_mph == expected
