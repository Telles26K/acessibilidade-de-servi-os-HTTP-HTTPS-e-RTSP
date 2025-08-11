import requests
import socket

ips = ['XX.XXX.XX.XXX'] # esse campo deve ser substituído pelo IP que você deseja testar
def test_http(ip, port=80, timeout=10):
    url = f'http://{ip}:{port}'
    try:
        r = requests.get(url, timeout=timeout)
        if r.status_code == 200:
            print(f"[HTTP] {ip}:{port} - Acessível")
            return True
        else:
            print(f"[HTTP] {ip}:{port} - Respondeu código {r.status_code}")
            return False
    except requests.RequestException:
        print(f"[HTTP] {ip}:{port} - Não acessível")
        return False

def test_https(ip, port=443, timeout=10):
    url = f'https://{ip}:{port}'
    try:
        r = requests.get(url, timeout=timeout, verify=False) 
        if r.status_code == 200:
            print(f"[HTTPS] {ip}:{port} - Acessível")
            return True
        else:
            print(f"[HTTPS] {ip}:{port} - Respondeu código {r.status_code}")
            return False
    except requests.RequestException:
        print(f"[HTTPS] {ip}:{port} - Não acessível")
        return False

def test_rtsp(ip, port=554, timeout=10):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((ip, port))
        print(f"[RTSP] {ip}:{port} - Porta aberta")
        sock.close()
        return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        print(f"[RTSP] {ip}:{port} - Porta inacessível")
        return False

def main():
    for ip in ips:
        print(f"\nTestando IP: {ip}")
        test_http(ip, 80)
        test_http(ip, 8080)  
        test_https(ip, 443)   
        test_rtsp(ip, 554)

if __name__ == '__main__':
    main()
