from openai import AsyncOpenAI

from core.conf import api_secret_key as key


client = AsyncOpenAI(
    base_url='https://api.gapgpt.app/v1',
    api_key=key
)
# I will use "send_to_ai" in an endpoint, But when will the line above run?

async def send_to_ai(message: str) -> str:

    response = await client.chat.completions.create(
        model="gapgpt-qwen-3.5",
        messages=[
            {"role": "user", "content": message}
        ]
    )

    return response.choices[0].message.content


async def send_ai_messages(message: list[dict]) -> str:

    response = await client.chat.completions.create(
        model = "gapgpt-qwen-3.5",
        messages = message
    )

    return response.choices[0].message.content


async def get_response() -> None:

    res = await send_to_ai('''''')

    print("Will it be printed before res gets ready?") # Nope.
    # What should I say in FastAPI instead of asyncio.gather(n1, n2 .....) ?

    print(res)