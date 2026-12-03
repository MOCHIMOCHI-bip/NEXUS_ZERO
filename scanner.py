import subprocess
import socket
import json
from concurrent.futures import ThreadPoolExecutor
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def get_local_prefix():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        prefix = ".".join(local_ip.split(".")[:-1])
        return local_ip, prefix
    except Exception:
        return None, None

def ping_ip(ip):
    res = subprocess.run(
        ["ping", "-c", "1", "-W", "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    if res.returncode == 0:
        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except Exception:
            hostname = "Perangkat Aktif"
        return (ip, hostname)
    return None

def scan_local_devices():
    local_ip, prefix = get_local_prefix()
    if not prefix or local_ip.startswith("10.") or local_ip.startswith("100."):
        console.print(Panel(
            "[yellow]HP sedang memakai Data Seluler (bukan Wi-Fi/Hotspot).\nHubungkan HP ke Wi-Fi atau nyalakan Hotspot terlebih dahulu untuk memindai perangkat sekitar.[/yellow]",
            border_style="yellow"
        ))
        return

    console.print(f"\n[bold cyan]Memindai jaringan lokal {prefix}.1 - {prefix}.254 (IP kamu: {local_ip})...[/bold cyan]")
    ips = [f"{prefix}.{i}" for i in range(1, 255)]
    active_devices = []

    with ThreadPoolExecutor(max_workers=50) as executor:
        for result in executor.map(ping_ip, ips):
            if result:
                active_devices.append(result)

    if active_devices:
        table = Table(title="Perangkat Aktif di Jaringan Lokal", border_style="cyan")
        table.add_column("Alamat IP", style="bold green")
        table.add_column("Keterangan / Hostname", style="magenta")
        table.add_column("Status", style="cyan")
        for ip, host in active_devices:
            label = f"{host} (HP Kamu)" if ip == local_ip else host
            table.add_row(ip, label, "ONLINE")
        console.print(table)
    else:
        console.print("[yellow]Tidak ada perangkat lain yang merespons ping di jaringan ini.[/yellow]")

def scan_wifi_signals():
    console.print("\n[bold magenta]Memindai sinyal router Wi-Fi di sekitar (Termux:API)...[/bold magenta]")
    try:
        output = subprocess.check_output(["termux-wifi-scaninfo"], text=True, timeout=15)
        networks = json.loads(output)
        if not networks:
            console.print("[yellow]Tidak ada Wi-Fi ditemukan. Pastikan Lokasi/GPS HP aktif.[/yellow]")
            return

        table = Table(title="Sinyal Wi-Fi Sekitar", border_style="magenta")
        table.add_column("Nama Wi-Fi (SSID)", style="bold white")
        table.add_column("Sinyal", style="green")
        table.add_column("Frekuensi", style="cyan")

        for net in sorted(networks, key=lambda x: x.get("rssi", -100), reverse=True)[:10]:
            ssid = net.get("ssid") or "<Hidden SSID>"
            rssi = f"{net.get('rssi', 'N/A')} dBm"
            freq_val = net.get("frequency_mhz") or net.get("frequency") or "N/A"
            table.add_row(ssid, rssi, f"{freq_val} MHz")
        console.print(table)
    except Exception as e:
        console.print(f"[bold red]Error Termux:API:[/bold red] {e}")

if __name__ == "__main__":
    scan_local_devices()
    scan_wifi_signals()
