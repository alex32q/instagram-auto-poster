from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import random

OUT = Path("output")
OUT.mkdir(exist_ok=True)
QUOTES = [
"खामोशी भी बहुत कुछ कह जाती है, बस समझने वाला चाहिए।", "हर मुस्कान के पीछे एक कहानी छिपी होती है।",
"वक्त बदलता है, और वक्त के साथ लोग भी।", "खुद की कदर करना सीखो, दुनिया खुद कदर करेगी।",
"कुछ सपने नींद से नहीं, हिम्मत से पूरे होते हैं।", "जो आज मुश्किल है, वही कल तुम्हारी ताकत बनेगा।",
"रिश्ते शब्दों से नहीं, एहसास से निभते हैं।", "कभी-कभी अकेले चलना ही सही रास्ता होता है।",
"दिल साफ रखो, हिसाब वक्त खुद करेगा।", "उम्मीद मत छोड़ो, कहानी अभी बाकी है।",
"चेहरे नहीं, इरादे पढ़ना सीखो।", "सब्र रखो, अच्छा वक्त भी आएगा।",
"जो अपना है, वह समझेगा; जो नहीं, वह बहाना बनाएगा।", "छोटी शुरुआत भी बड़े बदलाव की वजह बन सकती है।",
"खुद से जीतना ही सबसे बड़ी जीत है।"]
FONT = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"

def wrap(text, font, draw, width):
    lines, line = [], ""
    for word in text.split():
        test = (line + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= width: line = test
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines

chosen = random.sample(QUOTES, 10)
with (OUT / "captions.txt").open("w", encoding="utf-8") as cap:
    for i, quote in enumerate(chosen, 1):
        img = Image.new("RGB", (1080, 1350), (28, 34, 58))
        draw = ImageDraw.Draw(img)
        font = ImageFont.truetype(FONT, 66)
        brand_font = ImageFont.truetype(BOLD, 30)
        lines = wrap(quote, font, draw, 850)
        y = (1350 - len(lines) * 105) // 2
        for line in lines:
            box = draw.textbbox((0, 0), line, font=font)
            draw.text(((1080 - (box[2]-box[0]))//2, y), line, font=font, fill="white")
            y += 105
        brand = "@mr_x_shyari"
        box = draw.textbbox((0, 0), brand, font=brand_font)
        draw.text(((1080-(box[2]-box[0]))//2, 1230), brand, font=brand_font, fill=(225,195,155))
        img.save(OUT / f"quote_{i:02d}.png", optimize=True)
        cap.write(f"{i:02d}. {quote}\n\n{quote} ❤️\nFollow @mr_x_shyari\n\n#hindiquotes #sadquotes #lifequotes #realityquotes #shayari #hindishayari #emotionalquotes\n\n")
print("Generated 10 quote images and captions in output/.")
