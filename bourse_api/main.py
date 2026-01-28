"""dfsd"""

from fastapi import APIRouter

a = APIRouter()

d = APIRouter()

a = (
    "55555555555555555555555555555555555555555555555555555555555"
    + "ddddd"
    + "xcvxvxcvxcv"
    + "sdfdsfsdf"
    + "dfsd"
)


def test(a: int) -> int:
    """
    Summary

    Args:
        a (int): _description_

    Returns:
        int: _description_
    """
    return a


def check(bam: str) -> str:
    """
    _summary_

    Args:
        bam (str): _description_

    Returns:
        str: _description_
    """
    return bam + "sdfs"
