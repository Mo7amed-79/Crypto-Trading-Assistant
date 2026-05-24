from app.ai.llm_client import LLMClient
from app.ai.signal_generator import generate_signal


def process_ai(market, news):
    llm = LLMClient()
    # flatten context and call LLM client
    prompt = {
        'market': [p.dict() for p in market],
        'news': [n.dict() for n in news]
    }
    response = llm.analyze(prompt)
    signal = generate_signal(response, market)
    return signal
