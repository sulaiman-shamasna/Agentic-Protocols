# a2a_globalship_card.py
# Import the necessary data structures from the a2a-sdk library.
from a2a.types import AgentCard, AgentSkill, AgentCapabilities

# 1. Define the specific skill the GlobalShip agent offers.
track_package_skill = AgentSkill(
    id='track_package_by_id',
    name='Track Package',
    description='Retrieves the real-time shipping status for a given order ID.',
    examples=['Track my order #12345', 'Where is package #12345?'],
    tags=['shipping', 'tracking', 'logistics']  # Required field for categorization
)

# 2. Create the main Agent Card for the GlobalShip Tracking Agent.
globalship_agent_card = AgentCard(
    name='GlobalShip Tracking Agent',
    description='A specialized agent for tracking package and shipment status for GlobalShip, Inc.',
    url='https://api.globalship.com/a2a',
    version='1.0.0',  # Required: Semantic versioning for the agent
    
    skills=[track_package_skill],
    default_input_modes=['text/plain'],
    default_output_modes=['text/plain'],
    capabilities=AgentCapabilities(streaming=False),
)

# This AgentCard would be served as JSON from the agent's public URL, making it discoverable.
if __name__ == "__main__":
    import json
    print("GlobalShip Agent Card:")
    print(json.dumps(globalship_agent_card.model_dump(), indent=2))