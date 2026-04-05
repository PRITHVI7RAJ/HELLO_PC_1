import matplotlib.pyplot as pt

def focus_graph():
    try:
        with open("focus.txt", "r") as file:
            raw = file.read().strip()

        if not raw:
            print("No focus data found in focus.txt")
            return

        content = [float(value) for value in raw.split(",") if value.strip()]
        if not content:
            print("No numeric focus values found in focus.txt")
            return

        x1 = list(range(len(content)))
        print(content)

        pt.plot(x1, content, color="red", marker="o")
        pt.title("YOUR FOCUSED TIME", fontsize=16)
        pt.xlabel("Times", fontsize=14)
        pt.ylabel("Focus Time", fontsize=14)
        pt.grid()
        pt.show()
    except FileNotFoundError:
        print("focus.txt not found")
    except ValueError as e:
        print("Invalid focus data:", e)
    except Exception as e:
        print("Error:", e)