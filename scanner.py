import subprocess
import json
import shutil
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def scan_local_devices():
    console.print("\n[bold cyan]Memindai perangkat di jaringan lokal (ARP Table)...[/bold cyan]")
    ip_cmd = shutil.which("ip") or "/system/bin/ip"
    try:
        output = subprocess.check_output([ip_cmd, "neigh"], text=True)
        table = Table(title="Perangkat Terdeteksi di Wi-Fi / Hotspot Lokal", border_style="cyan")
        table.add_column("Alamat IP", style="bold green")
        table.add_column("Interface", style="yellow")
        table.add_column("MAC Address", style="magenta")
        table.add_column("Status", style="cyan")

        found = False
        for line in output.strip().splitlines():
            parts = line.split()
            if len(parts) >= 4:
                ip_addr = parts[0]
                iface = parts[2] if "dev" in parts else "-"
                mac = parts[4] if "lladdr" in parts else "Tidak tersedia"
                state = parts[-1]
                if state in ["REACHABLE", "STALE", "DELAY", "PROBE"]:
                    table.add_row(ip_addr, iface, mac, state)
                    found = True

        if found:
            console.print(table)
        else:
            console.print(Panel("[yellow]Belum ada perangkat lain terdeteksi di jaringan lokal. Pastikan HP terhubung ke Wi-Fi atau menyalakan Hotspot.[/yellow]", border_style="yellow"))
    except Exception as e:
        console.print(f"[bold red]Gagal memindai jaringan lokal:[/bold red] {e}")

def scan_wifi_signals():
    console.print("\n[bold magenta]Memindai sinyal router Wi-Fi di sekitar (Termux:API)...[/bold magenta]")
    try:
        output = subprocess.check_output(["termux-wifi-scaninfo"], text=True, timeout=15)
        networks = json.loads(output)

        if not networks:
            console.print("[yellow]Tidak ada jaringan Wi-Fi ditemukan. Pastikan Lokasi/GPS HP aktif.[/yellow]")
            return

        table = Table(title="Sinyal Wi-Fi Sekitar", border_style="magenta")
        table.add_column("Nama Wi-Fi (SSID)", style="bold white")
        table.add_column("Kekuatan Sinyal", style="green")
        table.add_column("Frekuensi", style="cyan")
        table.add_column("BSSID", style="dim")

        for net in sorted(networks, key=lambda x: x.get("rssi", -100), reverse=True)[:10]:
            ssid = net.get("ssid") or "<Hidden SSID>"
            rssi = f"{net.get('rssi', 'N/A')} dBm"
            freq_val = net.get("frequency_mhz") or net.get("frequency") or "N/A"
            freq = f"{freq_val} MHz"
            bssid = net.get("bssid", "-")
            table.add_row(ssid, rssi, freq, bssid)

        console.print(table)
    except subprocess.TimeoutExpired:
        console.print("[bold red]Timeout:[/bold red] Pastikan izin Lokasi di aplikasi Termux:API sudah aktif.")
    except Exception as e:
        console.print(f"[bold red]Error Termux:API:[/bold red] {e}")

if __name__ == "__main__":
    scan_local_devices()
    scan_wifi_signals()
