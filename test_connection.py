from bot.client import get_client

try:
    client = get_client()

    print(client.ping())

    print("Connected Successfully")

except Exception as e:
    print("Connection Failed")
    print(e)