from typing import List, Dict

def filter_by_state(data: List[Dict], state: str = 'EXECUTED') -> List[Dict]:
    """
    Фильтрует список словарей по значению ключа 'state'.
    :param data: Список словарей с ключами 'id', 'state', 'date'.
    :param state: Значение для фильтрации (по умолчанию 'EXECUTED').
    :return: Отфильтрованный список словарей.
    """
    return [item for item in data if item.get('state') == state]


def sort_by_date(data: List[Dict], reverse: bool = True) -> List[Dict]:
    """
    Сортирует список словарей по ключу 'date'.
    :param data: Список словарей с ключами 'id', 'state', 'date'.
    :param reverse: Порядок сортировки (True — по убыванию, False — по возрастанию).
    :return: Отсортированный список словарей.
    """
    return sorted(data, key=lambda x: x['date'], reverse=reverse)

