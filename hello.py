"""
This a demo file for GitHub
"""


def odd_even(num: int) -> bool:
    """
    This function will return True if the number is odd or False if it is even.
    :param num:
    :return bool:
    """
    if num % 2 == 0:
        print("Even")
        return True
    else:
        print("odd")
        return False