import pytest
from src.processing.core import filter_by_state, sort_by_date

test_data = [
    {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
    {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
    {'id': 594226727, 'state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'},
    {'id': 615064591, 'state': 'CANCELED', 'date': '2018-10-14T08:21:33.419441'}
]


def test_filter_by_state_default():
    result = filter_by_state(test_data)
    assert len(result) == 2
    assert all(item['state'] == 'EXECUTED' for item in result)


def test_filter_by_state_custom():
    result = filter_by_state(test_data, state='CANCELED')
    assert len(result) == 2
    assert all(item['state'] == 'CANCELED' for item in result)


def test_sort_by_date_desc():
    result = sort_by_date(test_data)
    assert result[0]['date'] == '2019-07-03T18:35:29.512364'


def test_sort_by_date_asc():
    result = sort_by_date(test_data, reverse=False)
    assert result[0]['date'] == '2018-06-30T02:08:58.425572'