from src.features.signal_engine import SignalEngine


def test_signal():

    engine = SignalEngine()

    score = engine.score("Buy NIFTY breakout")

    assert score > 0