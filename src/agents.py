"""Debate agents that argue positions on a given topic."""

from dataclasses import dataclass, field


@dataclass
class Argument:
    """A single argument made by a debate agent."""

    position: str
    reasoning: str
    citations: list[str] = field(default_factory=list)
    rebuttal_to: str | None = None


class DebateAgent:
    """An AI agent that argues a specific position in a debate.

    Each agent is assigned a stance (for/against) and generates
    arguments with supporting citations.
    """

    def __init__(self, name: str, stance: str, model: str = "claude-sonnet-4-20250514"):
        """Initialise a debate agent.

        Args:
            name: Display name for the agent.
            stance: The position this agent defends (e.g. "for", "against").
            model: The LLM model to use for generation.
        """
        self.name = name
        self.stance = stance
        self.model = model
        self.history: list[Argument] = []

    def argue(self, topic: str, opponent_argument: Argument | None = None) -> Argument:
        """Generate an argument for the agent's position.

        Args:
            topic: The debate topic.
            opponent_argument: The most recent argument from the opponent, if any.

        Returns:
            An Argument with position, reasoning, and citations.
        """
        raise NotImplementedError("TODO: implement argue — call the LLM to generate a reasoned argument with citations")

    def summarise_position(self) -> str:
        """Summarise this agent's overall position based on debate history.

        Returns:
            A concise summary of the agent's argued position.
        """
        raise NotImplementedError("TODO: implement summarise_position — distil the agent's debate history into a summary")
