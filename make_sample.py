"""Create a sample image containing public test card data (not a real card)."""
from PIL import Image, ImageDraw, ImageFont

image = Image.new("RGB", (900, 420), "white")
draw = ImageDraw.Draw(image)
font = ImageFont.load_default(size=36)
rows = [
    "SAMPLE PAYMENT FORM (dummy data)",
    "Name: Test User",
    "Card Number: 4111 1111 1111 1111",
    "Expiry: 12/30",
    "CVV: 123",
    "Order ID: 1234567890123",
]
for i, row in enumerate(rows):
    draw.text((40, 30 + i * 62), row, fill="black", font=font)
image.save("samples/input.png")
