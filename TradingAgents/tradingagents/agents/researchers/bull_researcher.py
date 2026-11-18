from tradingagents.agents.context import get_language_instruction
from tradingagents.agents.researchers.debate_turn import run_debate_speaker


def create_bull_researcher(llm):
    def bull_node(state) -> dict:
        return run_debate_speaker(llm, state, "bull", get_language_instruction())

    return bull_node
