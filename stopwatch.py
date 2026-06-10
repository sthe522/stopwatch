import tkinter as tk

app = tk.Tk()
app.title("Stopwatch")



time = 0
running = False

def update():
    global time
    if running:
        time += 1

        mins = time // 6000
        secs = (time // 100) % 60
        millis = time % 100

        label.config(text=f"{mins:02}:{secs:02}.{millis:02}")
        app.after(10, update)

def start():
    global running
    if not running:
        running = True
        update()

def stop():
    global running
    running = False 
 
def reset():
    global time, running
    time = 0
    running = False
    label.config(text="00:00.00")





label = tk.Label(app, text="00:00.00", font=("Arial", 30, "bold"))
label.pack(pady=10)

tk.Button(app, text="Start", command=start,bg= "black",fg="white").pack(anchor= "w")
tk.Button(app, text="Stop", command=stop,bg= "red",fg="white").pack(anchor= "w")
tk.Button(app, text="Reset", command=reset,bg= "blue",fg="white").pack(anchor= "e")
tk.Button(app, text="exit", command=app.destroy,bg= "gray",fg="white").pack(anchor= "e",pady=4)


app.mainloop()