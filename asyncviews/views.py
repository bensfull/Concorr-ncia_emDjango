import asyncio
from time import sleep
import httpx
from django.http import HttpResponse,JsonResponse
import time


# async def http_call_async():
#     for num in range(1, 6):
#         await asyncio.sleep(1)
#         print(num)
#     async with httpx.AsyncClient() as client:
#         r = await client.get("https://httpbin.org/")
#         print(r)

# def http_call_sync():
#     for num in range(1, 6):
#         sleep(1)
#         print(num)
#     r = httpx.get("https://httpbin.org/")
#     print(r)

# async def async_view(request):
#     loop = asyncio.get_event_loop()
#     loop.create_task(http_call_async())
#     return HttpResponse("Non-blocking HTTP request")

# def sync_view(request):
#     http_call_sync()
#     return HttpResponse("Blocking HTTP request")


# EXERCICIO


async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)

        async with httpx.AsyncClient() as client:
            r = await client.get("https://httpbin.org")
            print(r)


async def async_view(request):
    loop = asyncio.get_event_loop()
    loop.create_task(http_call_async())

    return HttpResponse("Non-blocking HTTP request")


async def contador_view(request):
    inicio = time.perf_counter()
    contador = []

    for numero in range(1, 6):
        await asyncio.sleep(1)
        contador.append(numero)
        print(f"Contador: {numero}")

    fim = time.perf_counter()
    tempo_total = round(fim - inicio, 2)

    return JsonResponse({
        "mensagem": "Contagem finalizada",
        "contador": contador,
        "tempo_total": tempo_total
    })