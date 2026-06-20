import os
from dotenv import load_dotenv
from langfuse import Langfuse


def main():
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    load_dotenv(env_path)

    secret_key = os.getenv("LANGFUSE_SECRET_KEY")
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    base_url = os.getenv("LANGFUSE_BASE_URL")

    if not secret_key and not public_key:
        raise SystemExit("Missing LANGFUSE_SECRET_KEY or LANGFUSE_PUBLIC_KEY in .env")

    client = Langfuse(secret_key=secret_key, public_key=public_key, base_url=base_url)

    print("Creating a Langfuse event to verify logging...")

    event = client.create_event(
        name="test_event",
        input={"message": "Hello from Langfuse test app"},
        metadata={"status": "ok"},
    )

    print("Event created.")
    print("Event object:", event)

    try:
        client.flush()
        print("Flush completed.")
    except Exception as exc:
        print("Flush failed:", exc)
        ##new comment example
        


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
##new comment