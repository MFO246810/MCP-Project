import tkinter as tk
from tkinter import ttk
import asyncio
from mcp_client import MCPClient

McpClient = MCPClient()
global result 
async def connect_to_mcp_server():
    await McpClient.connect_to_server("mcp-server.py")

loop = asyncio.get_event_loop()
loop.create_task(connect_to_mcp_server())
window = tk.Tk()
window.configure(bg="white")
window.title("Text-to-Website")

def reset_ui_to_first_page():
    # Destroy all widgets in the window
    for widget in window.winfo_children():
        widget.destroy()
    # Rebuild the first page
    build_first_page()

def packWebsite():
    # Website title
    title = tk.Label(
        window,
        text="Text-to-Website",
        bg="white",
        font=("Courier", 75, "bold"))
    title.pack(anchor="n", padx=15, pady=15)

    # Subtitle
    subtitle = tk.Label(
        window,
        text="The world's first one-click utility for creating and maintaining the website of your dreams!",
        bg="white",
        fg="gray",
        font=("Courier", 20),
        wraplength=1000)
    subtitle.pack(padx=15, pady=15)

    def onEnter(event=None):
        async def async_handler():
            user_text = promptBox.get("1.0", "end-1c")
            result = await McpClient.process_query(user_text)
            print(result)
            transition()
    
        # Schedule the coroutine without awaiting it directly
        loop.create_task(async_handler())
        return "break" 

    # Prompt box
    promptOutline = tk.Frame(window, bg="red", padx=5, pady=5)
    promptOutline.pack(side="bottom", padx=80, pady=80)
    promptBox = tk.Text(
        promptOutline,
        height=3,
        font=("Courier", 20),
        bg="white",
        wrap="word")
    promptBox.pack()
    promptBox.bind("<Return>", onEnter)
    

    fadeSteps = 50
    currentStep = 0

    def transition():
        nonlocal currentStep
        currentStep += 1
        gray = int(255 * (currentStep / fadeSteps))  # 0=black, 255=white
        blackColor = f"#{gray:02x}{gray:02x}{gray:02x}"
        redColor = f"#{255:02x}{int(255 * (currentStep / fadeSteps)):02x}{int(255 * (currentStep / fadeSteps)):02x}"
        title.config(fg=blackColor)
        subtitle.config(fg=blackColor)
        promptBox.config(fg=blackColor)
        promptOutline.config(bg=redColor)
        if currentStep < fadeSteps:
            window.after(50, transition)  # schedule next step
        else:
            title.pack_forget()
            subtitle.pack_forget()
            promptOutline.pack_forget()
            promptOutline.pack(side="top", padx=80, pady=10)

            fade_in_prompt(0, fadeSteps)

    def fade_in_prompt(step, max_steps):
        global result
        t = step / max_steps
        # Frame fade from white to red
        r = 255
        g = int(255 * (1 - t))
        b = int(255 * (1 - t))
        outline_color = f"#{r:02x}{g:02x}{b:02x}"
        promptOutline.config(bg=outline_color)
        
        # Text fade from white to black
        gray = int(255 * (1 - t))
        text_color = f"#{gray:02x}{gray:02x}{gray:02x}"
        promptBox.config(fg=text_color, state="disabled")
        
        if step < max_steps:
            window.after(50, fade_in_prompt, step + 1, max_steps)

        # Result box
        resultOutline = tk.Frame(window, bg="red", padx=5, pady=5)
        resultOutline.pack(side="top", padx=80, pady=80)
        resultBox = tk.Text(
            resultOutline,
            font=("Courier", 15),
            bg="white",
            wrap="word")
        resultBox.pack()
        resultBox.insert("1.0", result)
        resultBox.config(state="disabled")

def build_first_page():
    # Corner reset button
    T2WbuttonOutline = tk.Frame(window, bg="red", padx=5, pady=5)
    T2WbuttonOutline.pack(anchor="nw", padx=20, pady=20)
    T2Wbutton = tk.Button(
        T2WbuttonOutline,
        text="T2W",
        relief="flat",
        bg="white",
        fg="black",
        font=("Courier", 30, "bold"),
        command=reset_ui_to_first_page)  # resets UI
    T2Wbutton.pack()

    # Initial main page content
    packWebsite()

# Build the first page once
build_first_page()

loop = asyncio.get_event_loop()

async def tk_loop():
    try:
        while True:
            window.update()          # keep Tkinter responsive
            await asyncio.sleep(0.01)  # allow async tasks to run
    except tk.TclError:
        pass  # window closed

# Run the integrated loop
loop.run_until_complete(tk_loop())
