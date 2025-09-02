import asyncio
import httpx
from django.http import HttpResponse

async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)

    timeout = httpx.Timeout(10.0)  # 10 segundos em vez do padrão (~5)
    async with httpx.AsyncClient(timeout=timeout) as client:
        try:
            r = await client.get("https://jsonplaceholder.typicode.com/todos/1")
            if r.status_code == 200:
                print(r.json())
            else:
                print(f"Erro HTTP: {r.status_code}, conteúdo: {r.text}")
        except httpx.ReadTimeout:
            print("Timeout: O servidor demorou demais para responder.")


async def async_view(request):
    asyncio.create_task(http_call_async())
    return HttpResponse("Non-blocking HTTP request")