import socket

# create raw socket
sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)

# bind to the local IP
host = socket.gethostbyname(socket.gethostname())
sniffer.bind((host, 0))

# include IP headers in the capture
sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)

# enable promiscuous mode (Windows)
sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

print("Starting packet capture...")
for _ in range(10):
    raw_data = sniffer.recvfrom(65535)[0]
    print(raw_data)

# disable promiscuous mode
sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_OFF)
