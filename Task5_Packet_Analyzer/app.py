import threading
from flask import Flask, render_template
from flask_socketio import SocketIO
from scapy.all import sniff, IP, TCP, UDP, ICMP

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_packet_key!'
socketio = SocketIO(app, cors_allowed_origins="*")

sniffer_thread = None
is_sniffing = False

def packet_callback(packet):
    """Processes each captured packet and broadcasts if sniffing is active."""
    global is_sniffing
    if not is_sniffing:
        return
        
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto
        size = len(packet)

        if proto == 6: proto_name = "TCP"
        elif proto == 17: proto_name = "UDP"
        elif proto == 1: proto_name = "ICMP"
        else: proto_name = f"OTHER ({proto})"

        payload_data = "None / Encrypted"
        if packet.haslayer(TCP) and packet[TCP].payload:
            payload_data = str(packet[TCP].payload)[:60]
        elif packet.haslayer(UDP) and packet[UDP].payload:
            payload_data = str(packet[UDP].payload)[:60]

        packet_data = {
            "src": src_ip,
            "dst": dst_ip,
            "protocol": proto_name,
            "size": f"{size} bytes",
            "payload": payload_data
        }
        socketio.emit('new_packet', packet_data)

def start_sniffing():
    """Runs the Scapy sniffer loop while the active flag is true."""
    global is_sniffing
    print("[+] Scapy Sniffer Thread Activated.")
    sniff(prn=packet_callback, stop_filter=lambda p: not is_sniffing, store=False)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('toggle_capture')
def handle_toggle(data):
    """Handles explicit start/stop request signals from the web dashboard."""
    global is_sniffing, sniffer_thread
    action = data.get("action")
    
    if action == "start" and not is_sniffing:
        is_sniffing = True
        sniffer_thread = threading.Thread(target=start_sniffing, daemon=True)
        sniffer_thread.start()
        print("[⚡] Capture Started via UI Control")
        socketio.emit('status_change', {"status": "active"})
        
    elif action == "stop" and is_sniffing:
        is_sniffing = False
        print("[🛑] Capture Stopped via UI Control")
        socketio.emit('status_change', {"status": "inactive"})

@socketio.on('connect')
def handle_connect():
    # Signal current status to newly opened browser window
    status = "active" if is_sniffing else "inactive"
    socketio.emit('status_change', {"status": status})

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)