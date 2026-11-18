from tradingagents.agents.context import get_language_instruction
from tradingagents.agents.researchers.debate_turn import run_debate_speaker


def create_bear_researcher(llm):
    def bear_node(state) -> dict:
        return run_debate_speaker(llm, state, "bear", get_language_instruction())

    return bear_node
