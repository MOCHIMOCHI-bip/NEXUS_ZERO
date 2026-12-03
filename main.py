import os
import subprocess
import json
from rich import print as rprint
from rich.panel import Panel
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table
from scanner import scan_local_devices, scan_wifi_signals

console = Console()

BANNER = r"""
 _  _ ____ _  _ _  _ ____    ____ ____ ____ ____ 
 |\ | |___  \/  |  | [__     |___ |___ |__/  |  | 
 | \| |___ _/\_ |__| ___]    |    |___ |  \  |__| 
"""

def print_banner():
    # Menggunakan Rich untuk styling teks dengan warna cyan & ungu (magenta)
    console.print(f"[bold cyan]{BANNER}[/bold cyan]", justify="center")
    console.print("[bold magenta]=== NEXUS ZERO : AUTOMATION & UTILS ===[/bold magenta]", justify="center")
    console.print()

def check_battery():
    console.print("[yellow]Mengambil informasi baterai...[/yellow]")
    try:
        result = subprocess.run(["termux-battery-status"], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        
        table = Table(title="Status Baterai", title_style="bold cyan")
        table.add_column("Properti", style="magenta")
        table.add_column("Nilai", style="green")
        
        table.add_row("Persentase", f"{data.get('percentage')}%")
        table.add_row("Status", data.get('status'))
        table.add_row("Kesehatan", data.get('health'))
        table.add_row("Suhu", f"{data.get('temperature')}°C")
        table.add_row("Sumber Daya", data.get('plugged'))
        
        console.print(table)
    except subprocess.CalledProcessError:
        console.print("[bold red]Gagal mengambil status baterai. Pastikan paket 'termux-api' dan aplikasi Termux:API terinstal.[/bold red]")
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali ke menu")

def check_wifi():
    console.print("[yellow]Mengambil informasi Wi-Fi...[/yellow]")
    try:
        result = subprocess.run(["termux-wifi-connectioninfo"], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        
        table = Table(title="Status Wi-Fi", title_style="bold cyan")
        table.add_column("Properti", style="magenta")
        table.add_column("Nilai", style="green")
        
        table.add_row("SSID", data.get('ssid', 'N/A'))
        table.add_row("BSSID", data.get('bssid', 'N/A'))
        table.add_row("Kecepatan Link", f"{data.get('link_speed_mbps', 'N/A')} Mbps")
        table.add_row("IP Address", data.get('ip', 'N/A'))
        table.add_row("RSSI", f"{data.get('rssi', 'N/A')} dBm")
        
        console.print(table)
    except subprocess.CalledProcessError:
        console.print("[bold red]Gagal mengambil status Wi-Fi. Pastikan Wi-Fi aktif dan paket 'termux-api' terinstal.[/bold red]")
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali ke menu")

def run_scan_local_devices():
    try:
        scan_local_devices()
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali ke menu")

def run_scan_wifi_signals():
    try:
        scan_wifi_signals()
    except Exception as e:
        console.print(f"[bold red]Error: {e}[/bold red]")
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali ke menu")

def run_tidy_downloads():
    console.print("[yellow]Menjalankan Tidy Downloads...[/yellow]")
    try:
        # Jalankan skrip tidy_downloads.py dalam mode real run
        subprocess.run(["python3", "tidy_downloads.py", "--run"], check=True)
    except Exception as e:
        console.print(f"[bold red]Error saat menjalankan tidy_downloads.py: {e}[/bold red]")
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali ke menu")

def main():
    while True:
        os.system("clear")
        print_banner()
        
        console.print(Panel(
            "[1] Cek Status Baterai\n"
            "[2] Cek Informasi Wi-Fi\n"
            "[3] Scan Perangkat Lokal (ARP)\n"
            "[4] Scan Sinyal Wi-Fi Sekitar\n"
            "[5] Jalankan Tidy Downloads\n"
            "[6] Keluar",
            title="[bold yellow]MENU UTAMA[/bold yellow]",
            border_style="magenta",
            expand=False
        ))
        
        choice = Prompt.ask("\nPilih menu", choices=["1", "2", "3", "4", "5", "6"], default="6")
        
        if choice == "1":
            check_battery()
        elif choice == "2":
            check_wifi()
        elif choice == "3":
            run_scan_local_devices()
        elif choice == "4":
            run_scan_wifi_signals()
        elif choice == "5":
            run_tidy_downloads()
        elif choice == "6":
            console.print("[bold cyan]Terima kasih telah menggunakan NEXUS ZERO![/bold cyan]")
            break

if __name__ == "__main__":
    main()
