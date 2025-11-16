import socket
from crypto_utils import xor_bytes
import time

KEY_FILE = "final_key.bin"

def load_key():
    with open(KEY_FILE, "rb") as f:
        return f.read()

def main():
    key = load_key()

    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client.settimeout(2.0)

    print("[Alice] Sending 100 messages...")

    for msg_id in range(1, 101):
        msg = f"Hello Bob! This is message #{msg_id}".encode()
        encrypted = xor_bytes(msg, key)

        packet = f"{msg_id}".encode() + b"|" + encrypted

        retries = 0
        while retries < 3:
            client.sendto(packet, ("127.0.0.1", 5000))
            print(f"[Alice] Sending #{msg_id} (try {retries + 1})")

            try:
                ack = client.recvfrom(1024)[0]
                if ack == b"OK":
                    break
            except socket.timeout:
                retries += 1
                print(f"[Alice] No ACK for #{msg_id}, retrying...")

        if retries == 3:
            print(f"[Alice] Failed to deliver message #{msg_id}")
            return

    print("[Alice] Finished sending all messages.")

if __name__ == "__main__":
    main()

