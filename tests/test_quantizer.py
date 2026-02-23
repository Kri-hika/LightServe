# tests/test_quantizer.py
# Unit tests for the quantizer module

import pytest
from core.quantizer import Quantizer


def test_quantize_int8_not_implemented():
    q = Quantizer()
    with pytest.raises(NotImplementedError):
        q.quantize_int8(None)


def test_quantize_int4_not_implemented():
    q = Quantizer()
    with pytest.raises(NotImplementedError):
        q.quantize_int4(None)


def test_dequantize_not_implemented():
    q = Quantizer()
    with pytest.raises(NotImplementedError):
        q.dequantize(None, scale=1.0, zero_point=0)
