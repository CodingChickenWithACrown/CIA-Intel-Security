import tkinter as tk
from tkinter import ttk
import time
import random

class MamaJokeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CIA - Secure Access Terminal v3.7.2")
        self.root.geometry("800x500")
        self.root.resizable(False, False)
        self.root.configure(bg='#000000')
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('alt')
        style.configure("TButton", 
                       padding=8, 
                       font=('Consolas', 10),
                       foreground='#00ff00',
                       background='#003300',
                       fieldbackground='#000000',
                       borderwidth=1)
        style.configure("TLabel", 
                       font=('Consolas', 10),
                       foreground='#00ff00',
                       background='#000000')
        style.configure("TProgressbar",
                       background='#006600',
                       troughcolor='#001100',
                       bordercolor='#000000',
                       lightcolor='#00ff00',
                       darkcolor='#00cc00')
        
        self.setup_loading_screen()
        
    def setup_loading_screen(self):
        # Clear the window
        for widget in self.root.winfo_children():
            widget.destroy()
            
        self.root.configure(bg='#1a1a1a')
        
        # Header
        header_frame = ttk.Frame(self.root, style='TFrame')
        header_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(header_frame, 
                 text="███╗   ██╗ ██████╗ ████████╗").pack(anchor='w')
        ttk.Label(header_frame, 
                 text="████╗  ██║██╔═══██╗╚══██╔══╝").pack(anchor='w')
        ttk.Label(header_frame, 
                 text="██╔██╗ ██║██║   ██║   ██║   ",
                 font=('Consolas', 10, 'bold'),
                 foreground='#00ff00').pack(anchor='w')
        ttk.Label(header_frame, 
                 text="██║╚██╗██║██║   ██║   ██║   ").pack(anchor='w')
        ttk.Label(header_frame, 
                 text="██║ ╚████║╚██████╔╝   ██║   ",
                 foreground='#00ff00').pack(anchor='w')
                 
        ttk.Label(header_frame, 
                 text="CIA - Central Intelligence Agency",
                 font=('Consolas', 12, 'bold')).pack(pady=(10,0))
        ttk.Label(header_frame, 
                 text="TOP SECRET - EYES ONLY",
                 font=('Consolas', 10, 'bold'),
                 foreground='#ff0000').pack()
                 
        ttk.Separator(self.root, orient='horizontal').pack(fill='x', pady=10)
        
        # Loading bar
        self.progress = ttk.Progressbar(
            self.root, 
            orient='horizontal', 
            length=600, 
            mode='determinate',
            style='TProgressbar'
        )
        self.progress.pack(pady=20, padx=20)
        
        # Status frame
        status_frame = ttk.Frame(self.root)
        status_frame.pack(fill='x', padx=20, pady=10)
        
        # Status label
        ttk.Label(status_frame, 
                 text="STATUS:", 
                 font=('Consolas', 10, 'bold'),
                 foreground='#00ff00').pack(side='left')
        
        # Status text
        self.status = ttk.Label(
            status_frame, 
            text="Initializing secure connection to mainframe...",
            foreground='#00ff00',
            font=('Consolas', 10)
        )
        self.status.pack(side='left', padx=5)
        
        # Terminal output
        self.terminal = tk.Text(
            self.root,
            height=12,
            width=80,
            bg='#000000',
            fg='#00ff00',
            font=('Consolas', 9),
            insertbackground='#00ff00',
            highlightthickness=1,
            highlightbackground='#003300',
            wrap='word'
        )
        self.terminal.pack(padx=20, pady=10, fill='both', expand=True)
        self.terminal.insert('end', '> Initializing secure terminal session...\n')
        self.terminal.see('end')
        self.terminal.config(state='disabled')
        
        # Start the fake scanning process
        self.root.after(1000, self.update_scan)
    
    def update_scan(self):
        current = self.progress['value']
        if current < 100:
            # Update progress and status
            increment = random.randint(1, 8)
            if current + increment > 100:
                increment = 100 - current
            self.progress['value'] = current + increment
            
            # Update status and terminal output
            self.terminal.config(state='normal')
            if current < 20:
                status = "Establishing secure connection..."
                term_text = "> Connecting to secure server [OK]\n> Authenticating credentials... [OK]\n> Verifying security clearance... [OK]"
            elif current < 40:
                status = "Accessing mainframe..."
                term_text = "> Decrypting secure channel... [OK]\n> Connecting to CIA mainframe... [OK]"
            elif current < 60:
                status = "Analyzing classified data..."
                term_text = "> Accessing TOP SECRET database... [OK]\n> Retrieving sensitive information... [OK]"
            elif current < 80:
                status = "Processing intelligence..."
                term_text = "> Analyzing data patterns... [OK]\n> Cross-referencing with known assets... [OK]"
            else:
                status = "Finalizing operation..."
                term_text = "> Compiling report... [OK]\n> Securing connection... [OK]"
            
            if self.status['text'] != status:
                self.status.config(text=status)
                self.terminal.insert('end', f'\n{term_text}')
                self.terminal.see('end')
            
            self.terminal.config(state='disabled')
            self.root.after(random.randint(300, 800), self.update_scan)
        else:
            self.status.config(text="Access granted!")
            self.terminal.config(state='normal')
            self.terminal.insert('end', '\n> Authentication sequence complete. Welcome, Director.\n> Loading secure terminal...')
            self.terminal.see('end')
            self.terminal.config(state='disabled')
            self.root.after(1500, self.reveal_joke)
    
    def reveal_joke(self):
        # Clear the window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create a new terminal for the joke interface
        self.terminal = tk.Text(
            self.root,
            height=12,
            width=80,
            bg='#000000',
            fg='#00ff00',
            font=('Consolas', 9),
            insertbackground='#00ff00',
            highlightthickness=1,
            highlightbackground='#003300',
            wrap='word'
        )
        self.terminal.pack(padx=20, pady=10, fill='both', expand=True)
        
        # Add the initial terminal text
        self.terminal.insert('end', 
            "> WARNING: UNAUTHORIZED ACCESS DETECTED\n"
            "> This terminal has been compromised!\n\n"
            "> Initiating countermeasures...\n"
            "> ERROR: Countermeasure failed!\n\n"
            "> System override in progress...\n"
            "> Transferring control to new user...\n\n"
            "> Welcome to the YO MAMA JOKE TERMINAL\n"
            "> Security clearance: TOP FUNNY\n"
            "> Status: READY\n\n"
        )
        self.terminal.see('end')
        self.terminal.config(state='disabled')
        
        # Add a funny title
        title = ttk.Label(
            self.root,
            text="TERMINAL COMPROMISED",
            font=('Consolas', 18, 'bold'),
            foreground='#ff0000',
            background='#000000',
            wraplength=700
        )
        title.pack(pady=10)
        
        subtitle = ttk.Label(
            self.root,
            text="YOUR SECURITY IS A JOKE - LITERALLY",
            font=('Consolas', 10),
            foreground='#00ff00',
            background='#000000'
        )
        subtitle.pack(pady=(0,20))
        
        # Joke display frame
        joke_frame = ttk.Frame(self.root)
        joke_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Joke display
        self.joke_text = tk.StringVar()
        self.joke_text.set(">> Click below to access classified yo mama intelligence")
        
        joke_label = ttk.Label(
            joke_frame,
            textvariable=self.joke_text,
            font=('Consolas', 10),
            foreground='#00ff00',
            background='#000000',
            wraplength=700,
            justify='left',
            anchor='w'
        )
        joke_label.pack(fill='both', expand=True, pady=(0, 10))
        
        # Joke button
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill='x', pady=10)
        
        joke_btn = ttk.Button(
            button_frame,
            text="[ ACCESS CLASSIFIED JOKE DATABASE ]",
            command=self.generate_joke,
            style='TButton'
        )
        joke_btn.pack(pady=5)
        
        # Add some terminal-style text at the bottom
        ttk.Label(
            self.root,
            text="WARNING: All jokes are TOP SECRET and for authorized personnel only",
            font=('Consolas', 8),
            foreground='#ff0000',
            background='#000000'
        ).pack(side='bottom', pady=5)
    
    def generate_joke(self):
        jokes = [
            "[CLASSIFIED] Yo mama is so old, she still has a floppy disk labeled 'TOP SECRET'.",
            "[TOP SECRET] Yo mama is so fat, the NSA uses her as a data center.",
            "[EYES ONLY] Yo mama is so slow, even the CIA can't track her movements.",
            "[CODE RED] Yo mama is so ugly, she made a hacker turn off his webcam.",
            "[SECURITY BREACH] Yo mama is so dumb, she tried to hack the Pentagon with a calculator.",
            "[CONFIDENTIAL] Yo mama is so old, she knew the original code breakers at Bletchley Park.",
            "[TOP SECRET] Yo mama is so suspicious, even the FBI has a file on her... oh wait, that's just her grocery list.",
            "[CLASSIFIED] Yo mama is so slow, she makes Windows updates look fast.",
            "[EYES ONLY] Yo mama is so fat, she broke the encryption just by sitting on it.",
            "[CODE WORD: BANANA] Yo mama is so dumb, she thought a VPN was a Very Popular Napkin."
        ]
        
        # Update terminal with access log
        self.terminal.config(state='normal')
        self.terminal.insert('end', '\n> Accessing joke database... [GRANTED]')
        self.terminal.see('end')
        self.terminal.config(state='disabled')
        
        # Set the joke with a typing effect
        joke = random.choice(jokes)
        self.type_effect(joke, 0)
    
    def type_effect(self, text, index):
        if index < len(text):
            current_text = self.joke_text.get()
            self.joke_text.set(current_text[:2] + text[:index+1])
            self.root.after(30, lambda: self.type_effect(text, index + 1))

def main():
    root = tk.Tk()
    app = MamaJokeApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
