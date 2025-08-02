#sync example 

 #import time

# #step1
# print("Step 1: Importing necessary libraries and setting up the environment.")
# time.sleep(5)
# print("Libraries imported successfully.")

# #step2
# print("Step 2: Setting up the Gemini API key and checking its presence.")
# time.sleep(3)
# gemini_api = "YOUR_GEMINI_API_KEY"  # Replace with your actual Gemini API key
# print("Gemini API key set successfully.")



#async 

import asyncio 

async def importing():
    print("Step 1: Importing necessary libraries and setting up the environment.")
    await asyncio.sleep(5)
    print("Libraries imported successfully.")

async def setting():
    print("Step 2: Setting up the Gemini API key and checking its presence.")
    await asyncio.sleep(3)
    gemini_api = "YOUR_GEMINI_API_KEY"  # Replace with your actual Gemini API key
    print("Gemini API key set successfully.")
async def main():
    await asyncio.gather(
    importing(),
    setting()
    )
asyncio.run(main())