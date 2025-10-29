from a2a.client import A2AClient
from a2a.types import MessageSendParams
import httpx
import asyncio

from a2a_globalship_card import globalship_agent_card

async def get_shipping_status(order_id: str):
    # In a real scenario, the globalship_agent_card would be fetched from its URL.
    async with httpx.AsyncClient() as http_client:
        # 1. Initialize the client with the GlobalShip agent's card.
        client = A2AClient(
            httpx_client=http_client,
            agent_card=globalship_agent_card
        )
        
        message_payload = {
            'message': {
                'role': 'user',
                'parts': [
                    {'kind': 'text', 'text': f'Track order #{order_id}'}
                ]
            }
        }
        
        response = await client.send_message(params=MessageSendParams(**message_payload))
        
        status = response.artefact.parts[0].text
        print(f"Status for order #{order_id}: {status}")
        return status

async def demo():
    print("ShopSphere Agent requesting shipping status...\n")
    
    test_orders = ["12345", "67890", "11111", "99999"]
    
    for order_id in test_orders:
        print(f"\n--- Tracking Order #{order_id} ---")
        try:
            await get_shipping_status(order_id)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    print("Note: This is a conceptual demonstration.")
    print("In production, this would connect to a live A2A server.\n")
    # Uncomment the line below to run the demo
    asyncio.run(demo())