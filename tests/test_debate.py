"""Contract tests for the multi-agent debate system."""

import pytest

from src.agents import Argument, DebateAgent
from src.moderator import Moderator
from src.scoring import score_argument


class TestDebateAgent:
    """Test that a debate agent produces arguments with citations."""

    def test_agent_produces_argument_with_citations(self):
        """An agent's argue() must return an Argument with at least one citation."""
        agent = DebateAgent(name="TestAgent", stance="for")
        result = agent.argue(topic="Should AI be regulated?")

        assert isinstance(result, Argument), "argue() must return an Argument instance"
        assert result.position, "Argument must have a non-empty position"
        assert result.reasoning, "Argument must have non-empty reasoning"
        assert len(result.citations) >= 1, "Argument must include at least one citation"


class TestModerator:
    """Test that the moderator manages turn-taking correctly."""

    def test_moderator_manages_turn_taking(self):
        """run_debate() must produce entries alternating between agents for each round."""
        agent_a = DebateAgent(name="AgentA", stance="for")
        agent_b = DebateAgent(name="AgentB", stance="against")
        moderator = Moderator(agents=[agent_a, agent_b], max_rounds=2)

        transcript = moderator.run_debate("Is remote work better?")

        assert isinstance(transcript, list), "Transcript must be a list"
        assert len(transcript) == 4, "2 agents x 2 rounds = 4 entries"
        agents_in_order = [entry["agent"] for entry in transcript]
        assert agents_in_order == ["AgentA", "AgentB", "AgentA", "AgentB"], (
            "Agents must alternate turns"
        )

    def test_consensus_synthesis_from_opposing_views(self):
        """synthesize_consensus() must return a non-empty string from a transcript."""
        agent_a = DebateAgent(name="Pro", stance="for")
        agent_b = DebateAgent(name="Con", stance="against")
        moderator = Moderator(agents=[agent_a, agent_b])

        fake_transcript = [
            {
                "agent": "Pro",
                "round": 1,
                "argument": Argument(
                    position="for",
                    reasoning="AI boosts productivity.",
                    citations=["Smith 2024"],
                ),
            },
            {
                "agent": "Con",
                "round": 1,
                "argument": Argument(
                    position="against",
                    reasoning="AI poses safety risks.",
                    citations=["Jones 2024"],
                ),
            },
        ]

        consensus = moderator.synthesize_consensus(fake_transcript)
        assert isinstance(consensus, str), "Consensus must be a string"
        assert len(consensus) > 20, "Consensus must be a substantive summary"
