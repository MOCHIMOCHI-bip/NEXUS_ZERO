import os
import yt_dlp
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeRemainingColumn

console = Console()

def download_media():
    """Fungsi utama untuk mengunduh video/audio menggunakan yt-dlp dan rich progress bar ke /sdcard/Download."""
    console.clear()
    console.print(Panel(
        "[bold cyan]NEXUS ZERO - YT-DLP DOWNLOADER[/bold cyan]\n"
        "Unduh video (MP4) atau audio (MP3) langsung ke [yellow]/sdcard/Download[/yellow]",
        border_style="cyan",
        expand=False
    ))
    
    # 1. Input URL
    url = Prompt.ask("\n[bold green]Masukkan URL Video/Audio[/bold green]")
    if not url.strip():
        console.print("[bold red]URL tidak boleh kosong![/bold red]")
        Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali")
        return

    # 2. Pilihan Format
    console.print("\nPilih Format Unduhan:")
    console.print("[1] Video MP4 (Best Quality + MP4)")
    console.print("[2] Audio MP3 (Extracted Audio)")
    
    format_choice = Prompt.ask("Pilihan", choices=["1", "2"], default="1")
    
    # Pastikan direktori /sdcard/Download ada
    download_dir = "/sdcard/Download"
    os.makedirs(download_dir, exist_ok=True)
    
    ydl_opts = {
        'outtmpl': os.path.join(download_dir, '%(title)s.%(ext)s'),
    }
    
    if format_choice == "1":
        ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
        console.print("\n[yellow]Memproses unduhan Video MP4...[/yellow]")
    else:
        ydl_opts['format'] = 'bestaudio/best'
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]
        console.print("\n[yellow]Memproses unduhan Audio MP3...[/yellow]")
        
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeRemainingColumn(),
        console=console
    ) as progress:
        task_id = progress.add_task("[cyan]Menghubungkan ke media...", total=100)

        def ydl_hook(d):
            if d['status'] == 'downloading':
                total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
                downloaded = d.get('downloaded_bytes', 0)
                if total > 0:
                    pct = (downloaded / total) * 100
                    progress.update(task_id, completed=pct, total=100, description=f"[cyan]Mengunduh: {d.get('_percent_str', '')} ({d.get('_speed_str', 'N/A')})")
                else:
                    progress.update(task_id, description=f"[cyan]Mengunduh... {d.get('_percent_str', '0%')}")
            elif d['status'] == 'finished':
                progress.update(task_id, completed=100, description="[green]Unduhan selesai, memproses file...")

        ydl_opts['progress_hooks'] = [ydl_hook]

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            console.print(f"\n[bold green]Berhasil! File tersimpan di: {download_dir}[/bold green]")
        except Exception as e:
            console.print(f"\n[bold red]Gagal mengunduh:[/bold red] {e}")
            
    Prompt.ask("\nTekan [bold cyan]Enter[/bold cyan] untuk kembali")

if __name__ == "__main__":
    while True:
        download_media()
        again = Prompt.ask("Unduh lagi?", choices=["y", "n"], default="y")
        if again == "n":
            break
