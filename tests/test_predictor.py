from model.emotion_detector import emotion_predictor

def test_valid_input():
    result = emotion_predictor('I am happy')
    assert isinstance(result, dict)
    assert 'dominant_emotion' in result
    assert 'dominant_confidence' in result
