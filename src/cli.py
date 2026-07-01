"""Command-line interface for the multi-agent debate system."""

import argparse

from src.agents import DebateAgent
from src.moderator import Moderator


def main():
    """Run a multi-agent debate from the command line."""
    parser = argparse.ArgumentParser(description="Multi-Agent Debate System")
    parser.add_argument("--topic", required=True, help="The debate topic")
    parser.add_argument("--rounds", type=int, default=3, help="Number of debate rounds")
    args = parser.parse_args()

    agent_for = DebateAgent(name="Advocate", stance="for")
    agent_against = DebateAgent(name="Critic", stance="against")

    moderator = Moderator(agents=[agent_for, agent_against], max_rounds=args.rounds)
    transcript = moderator.run_debate(args.topic)

    print("\n=== Debate Transcript ===")
    for entry in transcript:
        print(f"\n[Round {entry['round']}] {entry['agent']}:")
        print(f"  {entry['argument'].reasoning}")

    consensus = moderator.synthesize_consensus(transcript)
    print(f"\n=== Consensus ===\n{consensus}")


if __name__ == "__main__":
    main()
