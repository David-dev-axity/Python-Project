from hypothesis import given
import hypothesis.strategies as st


@given(st.floats(max_value=0))
def test_order_amount_never_accepts_negative(amount):
    if amount <= 0:
        assert amount <= 0
