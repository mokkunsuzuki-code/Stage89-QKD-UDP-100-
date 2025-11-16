import socket
from crypto_utils import xor_bytes

KEY_FILE = "final_key.bin"

def load_key():
    with open(KEY_FILE, "rb") as f:
        return f.read()

def main():
    key = load_key()

    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind(("0.0.0.0", 5000))

    print("[Bob] Listening on UDP port 5000...")

    received = {}

    while True:
        data, addr = server.recvfrom(4096)

        msg_id_str, encrypted = data.split(b"|", 1)
        msg_id = int(msg_id_str.decode())

        decrypted = xor_bytes(encrypted, key).decode(errors="ignore")

        received[msg_id] = decrypted
        server.sendto(b"OK", addr)

        print(f"[Bob] Received #{msg_id}")

        # 100件受信したら終了
        if len(received) == 100:
            print("\n[Bob] All 100 messages received. Ordered result:")
            for i in range(1, 101):
                print(f"{i}: {received[i]}")
            break

if __name__ == "__main__":
    main()
