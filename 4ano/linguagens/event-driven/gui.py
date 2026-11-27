import argparse
import os
import queue
import socket
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, simpledialog
from tkinter.scrolledtext import ScrolledText

from config import IP_LOCAL, PORT

PROJECT_DIR = Path(__file__).resolve().parent
COLORS = {
    "background": "#111827",
    "panel": "#1f2937",
    "chat": "#17212f",
    "log": "#0b1220",
    "text": "#e5e7eb",
    "muted": "#9ca3af",
    "accent": "#38bdf8",
    "button": "#2563eb",
}


class ChatWindow:
    def __init__(self, root: tk.Tk, name: str, host: bool) -> None:
        self.root = root
        self.name = name
        self.host = host
        self.events: queue.Queue[tuple[str, str]] = queue.Queue()
        self.stopping = threading.Event()
        self.connection: socket.socket | None = None
        self.sessions: list[subprocess.Popen] = []
        self.server: subprocess.Popen | None = None

        self._build_window()

        if host:
            server_env = os.environ.copy()
            server_env["PYTHONIOENCODING"] = "utf-8"
            self.server = subprocess.Popen(
                [sys.executable, "-u", str(PROJECT_DIR / "server.py")],
                cwd=PROJECT_DIR,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                env=server_env,
            )
            threading.Thread(target=self._read_server_log, daemon=True).start()

        threading.Thread(target=self._connect_and_receive, daemon=True).start()
        self.root.after(100, self._process_events)

    def _build_window(self) -> None:
        self.root.title(f"Chat — {self.name}")
        self.root.configure(bg=COLORS["background"])
        self.root.geometry("900x720" if self.host else "720x560")
        self.root.minsize(620, 480)
        self.root.protocol("WM_DELETE_WINDOW", self.close)

        header = tk.Frame(self.root, bg=COLORS["background"], padx=16, pady=12)
        header.pack(fill=tk.X)
        tk.Label(
            header,
            text=f"CHAT  /  {self.name}",
            font=("Segoe UI", 15, "bold"),
            bg=COLORS["background"],
            fg=COLORS["text"],
        ).pack(side=tk.LEFT)

        self.status = tk.StringVar(value="Iniciando servidor..." if self.host else "Conectando...")
        tk.Label(
            header,
            textvariable=self.status,
            font=("Segoe UI", 9),
            bg=COLORS["background"],
            fg=COLORS["muted"],
        ).pack(side=tk.RIGHT)

        if self.host:
            tk.Button(
                header,
                text="+ Nova sessão",
                command=self._open_session,
                bg=COLORS["panel"],
                fg=COLORS["text"],
                activebackground=COLORS["button"],
                activeforeground="white",
                relief=tk.FLAT,
                padx=10,
                pady=5,
            ).pack(side=tk.RIGHT, padx=(0, 14))

        panes = tk.PanedWindow(
            self.root,
            orient=tk.VERTICAL,
            bg=COLORS["background"],
            sashwidth=8,
            relief=tk.FLAT,
            borderwidth=0,
        )
        panes.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 10))

        chat_panel = tk.Frame(panes, bg=COLORS["background"])
        self._section_label(chat_panel, "CONVERSA")
        self.chat = self._text_area(chat_panel, COLORS["chat"], ("Segoe UI", 10))
        panes.add(chat_panel, minsize=180, stretch="always")
        self.chat.tag_configure("system", foreground=COLORS["muted"])
        self.chat.tag_configure("own", foreground=COLORS["accent"])

        self.server_log: ScrolledText | None = None
        if self.host:
            log_panel = tk.Frame(panes, bg=COLORS["background"])
            self._section_label(log_panel, "EVENTOS DO SERVIDOR")
            self.server_log = self._text_area(
                log_panel,
                COLORS["log"],
                ("Consolas", 9),
            )
            panes.add(log_panel, minsize=130, stretch="always")

        footer = tk.Frame(self.root, bg=COLORS["background"], padx=16, pady=12)
        footer.pack(fill=tk.X, side=tk.BOTTOM, before=panes, pady=12)
        self.message = tk.Entry(
            footer,
            font=("Segoe UI", 11),
            bg=COLORS["panel"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            relief=tk.FLAT,
            state=tk.DISABLED,
        )
        self.message.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        self.message.bind("<Return>", self._send_message)
        self.send_button = tk.Button(
            footer,
            text="Enviar",
            command=self._send_message,
            state=tk.DISABLED,
            bg=COLORS["button"],
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief=tk.FLAT,
            padx=18,
            pady=6,
        )
        self.send_button.pack(side=tk.LEFT, padx=(8, 0))

    @staticmethod
    def _section_label(parent: tk.Widget, text: str) -> None:
        tk.Label(
            parent,
            text=text,
            anchor="w",
            font=("Segoe UI", 9, "bold"),
            bg=COLORS["background"],
            fg=COLORS["muted"],
        ).pack(fill=tk.X, pady=(0, 6))

    @staticmethod
    def _text_area(
        parent: tk.Widget,
        background: str,
        font: tuple[str, int],
    ) -> ScrolledText:
        text = ScrolledText(
            parent,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=font,
            bg=background,
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            relief=tk.FLAT,
            padx=10,
            pady=8,
        )
        text.pack(fill=tk.BOTH, expand=True)
        return text

    def _open_session(self) -> None:
        name = simpledialog.askstring("Nova sessão", "Nome do usuário:", parent=self.root)
        if name is None:
            return
        name = name.strip()
        if not name or len(name) > 30 or "\n" in name or "\r" in name:
            messagebox.showerror(
                "Nome inválido",
                "O nome precisa ter entre 1 e 30 caracteres.",
                parent=self.root,
            )
            return

        process = subprocess.Popen(
            [
                sys.executable,
                str(PROJECT_DIR / "gui.py"),
                "--name",
                name,
                "--client-only",
            ],
            cwd=PROJECT_DIR,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        self.sessions.append(process)

    def _read_server_log(self) -> None:
        if self.server is None or self.server.stdout is None:
            return
        for line in self.server.stdout:
            self.events.put(("log", line.rstrip("\r\n")))

    def _connect_and_receive(self) -> None:
        last_error: OSError | None = None
        for _ in range(50):
            if self.stopping.is_set():
                return
            if self.server is not None and self.server.poll() is not None:
                self.events.put(("status", "Servidor não iniciou; consulte o log."))
                return
            try:
                self.connection = socket.create_connection(
                    (IP_LOCAL, PORT),
                    timeout=0.25,
                )
                self.connection.settimeout(None)
                break
            except OSError as error:
                last_error = error
                self.stopping.wait(0.1)
        else:
            self.events.put(("status", f"Falha ao conectar: {last_error}"))
            return

        try:
            self.connection.sendall(f"JOIN:{self.name}\n".encode("utf-8"))
            self.events.put(("connected", f"Conectado a {IP_LOCAL}:{PORT}"))
            with self.connection.makefile("r", encoding="utf-8") as reader:
                for line in reader:
                    self.events.put(("chat", line.rstrip("\r\n")))
        except OSError as error:
            if not self.stopping.is_set():
                self.events.put(("status", f"Conexão encerrada: {error}"))
        finally:
            if self.connection is not None:
                self.connection.close()
                self.connection = None
            if not self.stopping.is_set():
                self.events.put(("disconnected", "Conexão encerrada."))

    def _send_message(self, _event: tk.Event | None = None) -> None:
        text = self.message.get().strip()
        if not text:
            return
        self.message.delete(0, tk.END)
        if text.lower() == "/sair":
            self.close()
            return
        if self.connection is None:
            self.status.set("Sem conexão com o servidor.")
            return
        try:
            self.connection.sendall(f"{text}\n".encode("utf-8"))
        except OSError as error:
            self.status.set(f"Falha ao enviar: {error}")

    def _process_events(self) -> None:
        while True:
            try:
                kind, text = self.events.get_nowait()
            except queue.Empty:
                break

            if kind == "log" and self.server_log is not None:
                self._append(self.server_log, text)
            elif kind == "chat":
                tag = "system" if text.startswith("***") else (
                    "own" if text.startswith(f"{self.name}:") else None
                )
                self._append(self.chat, text, tag)
            elif kind == "status":
                self.status.set(text)
            elif kind == "connected":
                self.status.set(text)
                self.message.configure(state=tk.NORMAL)
                self.send_button.configure(state=tk.NORMAL)
                self.message.focus_set()
            elif kind == "disconnected":
                self.status.set(text)
                self.message.configure(state=tk.DISABLED)
                self.send_button.configure(state=tk.DISABLED)

        self.root.after(100, self._process_events)

    @staticmethod
    def _append(widget: ScrolledText, text: str, tag: str | None = None) -> None:
        widget.configure(state=tk.NORMAL)
        widget.insert(tk.END, text + "\n", tag or ())
        widget.see(tk.END)
        widget.configure(state=tk.DISABLED)

    def close(self) -> None:
        self.stopping.set()
        if self.connection is not None:
            try:
                self.connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            self.connection.close()

        if self.host:
            for process in self.sessions:
                if process.poll() is None:
                    process.terminate()
            if self.server is not None and self.server.poll() is None:
                self.server.terminate()

        if self.host:
            for process in self.sessions:
                try:
                    process.wait(timeout=1)
                except subprocess.TimeoutExpired:
                    process.kill()
            if self.server is not None:
                try:
                    self.server.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    self.server.kill()
        self.root.destroy()


def main() -> None:
    parser = argparse.ArgumentParser(description="Chat gráfico com log de eventos")
    parser.add_argument("--name", help=argparse.SUPPRESS)
    parser.add_argument("--client-only", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    root = tk.Tk()
    root.withdraw()
    name = args.name or simpledialog.askstring("Identificação", "Seu nome:", parent=root)
    if name is None:
        root.destroy()
        return

    name = name.strip()
    if not name or len(name) > 30 or "\n" in name or "\r" in name:
        messagebox.showerror(
            "Nome inválido",
            "O nome precisa ter entre 1 e 30 caracteres.",
            parent=root,
        )
        root.destroy()
        return

    root.deiconify()
    ChatWindow(root, name, host=not args.client_only)
    root.mainloop()


if __name__ == "__main__":
    main()
