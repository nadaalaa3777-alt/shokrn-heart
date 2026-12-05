import math
import random
import tkinter as tk
import tkinter.font as tkf

W, H = 900, 800
BG = "#0a0000"
RED = (255, 70, 50)
GLOW = (255, 225, 225)

WORDS = [
    "شكراً", "Thank you", "Merci", "Gracias", "Danke", "Grazie",
    "Obrigado", "Teşekkürler", "Спасибо", "Дякую", "Dziękuję",
    "Ευχαριστώ", "谢谢", "ありがとう", "감사합니다", "धन्यवाद",
    "ขอบคุณ", "Cảm ơn", "Terima kasih", "Tack", "Dank je",
    "תודה", "متشکرم", "Asante", "Mahalo", "Köszönöm",
    "Děkuji", "Mulțumesc", "Kiitos", "Salamat",
]


def inside_heart(px, py, scale):
    x = (px - W / 2) / scale
    y = (H / 2 - 30 - py) / scale
    return (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0


def overlaps(box, boxes):
    return any(box[0] < b[2] and box[2] > b[0] and
               box[1] < b[3] and box[3] > b[1] for b in boxes)


def make_layout(root):
    rng = random.Random(11)
    scale = 300
    fonts, boxes, items, bag = {}, [], [], []
    # الكلمات الكبيرة الأول، وبعدين الصغيرة تملا الفراغات
    for size, tries in ((17, 700), (14, 1500), (11, 3500), (9, 5000)):
        font = fonts[size] = tkf.Font(root=root, family="Arial",
                                      size=-int(size * 1.25), weight="bold")
        for _ in range(tries):
            if not bag:
                bag = WORDS[:]
                rng.shuffle(bag)
            word = bag[-1]
            w, h = font.measure(word), font.metrics("linespace") * 0.85
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            box = (x - w / 2 - 3, y - h / 2, x + w / 2 + 3, y + h / 2)
            corners = [(cx, cy) for cx in (box[0], x, box[2])
                       for cy in (box[1], box[3])]
            if all(inside_heart(cx, cy, scale) for cx, cy in corners) \
                    and not overlaps(box, boxes):
                boxes.append(box)
                items.append((x, y, bag.pop(), font))
    # ترتيب الظهور: لفة حوالين القلب من بره لجوه
    def order(item):
        x, y = item[0] - W / 2, item[1] - H / 2
        ring = 0 if not inside_heart(item[0], item[1], 235) else 1
        return ring, math.atan2(x, -y) % (2 * math.pi)
    return sorted(items, key=order)


def mix(a, b, t):
    return "#%02x%02x%02x" % tuple(int(i + (j - i) * t) for i, j in zip(a, b))


def main():
    root = tk.Tk()
    root.title("Shokran Heart")
    cv = tk.Canvas(root, width=W, height=H, bg=BG, highlightthickness=0)
    cv.pack()
    items = make_layout(root)
    dark = (10, 0, 0)

    def fade(obj, step=0):
        if step <= 8:          # من الغامق للأبيض
            color = mix(dark, GLOW, step / 8)
        else:                  # ومن الأبيض للأحمر
            color = mix(GLOW, RED, (step - 8) / 14)
        cv.itemconfig(obj, fill=color)
        if step < 22:
            root.after(30, fade, obj, step + 1)

    def show(i=0):
        if i < len(items):
            x, y, word, font = items[i]
            fade(cv.create_text(x, y, text=word, font=font, fill=BG))
            root.after(45, show, i + 1)
        else:
            big = cv.create_text(W / 2, H - 45, text="شكراً ❤", fill=BG,
                                 font=("Arial", 32, "bold"))
            fade(big)

    show()
    root.mainloop()


if __name__ == "__main__":
    main()
