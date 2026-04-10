from socket import *
import time

HOST = '127.0.0.1'
PORT = 12000

client_socket = socket(AF_INET, SOCK_DGRAM)  # AF_INET for IPv4, SOCK_DGRAM for UDP

client_socket.settimeout(1)  # timeout 1 sek

pack_received = 0
packs_dropped = 0

# RTT = Round Trip Time
RTT_max = 0
RTT_min = float('inf')
RTT_tot = 0

for sequence_number in range(1, 11):
    try:

        # Creates message
        time_sent = time.time()
        message = f"Ping {sequence_number} {time_sent}"

        # Sends message
        client_socket.sendto(message.encode(), (HOST, PORT))
        # print(f"Sent: {message}")

        # Response
        try:
            response = client_socket.recvfrom(1024)
            time_received = time.time()

            # Calculate to RTT to ms
            RTT = (time_received - time_sent) * 1000

            print(f"Packet {sequence_number}: RTT = {RTT:.4f} ms.")
            if RTT > RTT_max:
                RTT_max = RTT
            if RTT < RTT_min:
                RTT_min = RTT
            RTT_tot += RTT

            pack_received += 1

        except timeout:
                packs_dropped +=1
                print(f"Packet {sequence_number}: Timed out.")

    except socket.timeout:
        print(f"Ping {sequence_number} timed out.")

# Stats

pack_stats = (packs_dropped / sequence_number) * 100
if pack_received > 0:
    RTT_AVG = RTT_tot / pack_received
else:
    RTT_AVG = 0

print(f"--- Statistics ---\n"
      f"{sequence_number} packets sent, {pack_received} packets received, {pack_stats:.0f}% packet loss.\n"
      f"Minimum RTT = {RTT_min:}ms, Maximum RTT = {RTT_max:}ms, AVG RTT = {RTT_AVG:}ms")


client_socket.close()

