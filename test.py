# test.py
import asyncio
from client import WeatherClient

async def main():
    print("Initializing Client...")
    client = WeatherClient()
    
    print("Fetching weather for London, Tokyo, and New York concurrently...")
    
    # 1. London (51.50, -0.12)
    # 2. Tokyo (35.68, 139.69)
    # 3. New York (40.71, -74.00)
    
    # We create the tasks but don't await them yet
    task1 = client.get_weather(51.50, -0.12)
    task2 = client.get_weather(35.68, 139.69)
    task3 = client.get_weather(40.71, -74.00)

    # asyncio.gather runs them all at the exact same time
    results = await asyncio.gather(task1, task2, task3)
    
    print("-" * 20)
    print(f"London Temperature:   {results[0]}°C")
    print(f"Tokyo Temperature:    {results[1]}°C")
    print(f"New York Temperature: {results[2]}°C")
    print("-" * 20)

    # Clean up
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())