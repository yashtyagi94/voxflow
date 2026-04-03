import torch
from transformers import Wav2Vec2Processor, Wav2Vec2Model

def load_wav2vec():
    processor = Wav2Vec2Processor.from_pretrained(
        "facebook/wav2vec2-base-960h"
    )
    model = Wav2Vec2Model.from_pretrained(
        "facebook/wav2vec2-base-960h"
    )
    model.eval()
    return processor, model
