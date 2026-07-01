"""Moderator that manages debate flow and synthesises consensus."""

from src.agents import Argument, DebateAgent


class Moderator:
    """Orchestrates a structured debate between agents and produces a consensus.

    The moderator manages turn-taking, enforces round limits, and
    synthesises a balanced conclusion from opposing arguments.
    """

    def __init__(self, agents: list[DebateAgent], max_rounds: int = 3):
        """Initialise the moderator.

        Args:
            agents: List of DebateAgent instances participating in the debate.
            max_rounds: Maximum number of debate rounds.
        """
        self.agents = agents
        self.max_rounds = max_rounds
        self.transcript: list[dict] = []

    def run_debate(self, topic: str) -> list[dict]:
        """Run a full debate on the given topic.

        Alternates turns between agents for the configured number of rounds.
        Each agent can rebut the previous agent's argument.

        Args:
            topic: The debate topic.

        Returns:
            A transcript — list of dicts with keys 'agent', 'round', and 'argument'.
        """
        raise NotImplementedError("TODO: implement run_debate — alternate turns between agents for max_rounds")

    def synthesize_consensus(self, transcript: list[dict]) -> str:
        """Synthesise a balanced consensus from the debate transcript.

        Analyses arguments from all sides and produces a nuanced
        conclusion that acknowledges the strongest points from each position.

        Args:
            transcript: The debate transcript from run_debate.

        Returns:
            A consensus summary string.
        """
        raise NotImplementedError("TODO: implement synthesize_consensus — use an LLM to produce a balanced conclusion")
