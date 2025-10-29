# a2a_globalship_server.py
# Import the necessary data structures for the agent's response logic.
from typing_extensions import override
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.utils import new_agent_text_message

class GlobalShipExecutor(AgentExecutor):
    """The execution logic for the GlobalShip Tracking Agent."""
    
    @override
    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        # Extract the order ID from the request message
        user_message = context.request.message.parts[0].text
        
        # Simple parsing for demonstration (in production, use proper NLP)
        order_id = "12345"  # Default
        if "#" in user_message:
            order_id = user_message.split("#")[-1].strip()
        
        # In a real agent, this would query a proprietary shipping database.
        # For now, we simulate different responses based on order ID
        shipping_database = {
            "12345": "In transit. Expected delivery: Tomorrow, by 8 PM.",
            "67890": "Delivered on October 28, 2025 at 3:45 PM.",
            "11111": "Order received. Awaiting shipment from warehouse."
        }
        
        shipping_status = shipping_database.get(
            order_id, 
            f"Order #{order_id} not found in our system."
        )
        
        # Package the result and enqueue it using the utility function
        event_queue.enqueue_event(new_agent_text_message(shipping_status))
    
    @override
    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        raise Exception('cancel not supported')

# Example of how to set up the server (simplified)
if __name__ == "__main__":
    print("GlobalShip A2A Server Executor is ready.")
    print("In production, this would be registered with an A2A server framework.")