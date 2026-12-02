
import qrcode

# URL
URL = "https://play.google.com/store/apps/details?id=com.martinatanasov.oasis"
IMAGE_FORMAT = "PNG"
FILE_NAME = "qrcode" + ".png"
FILL_COLOR = "black"
BACK_COLOR = "white"
X_DIMENSION = 300
Y_DIMENSION = 300

# Create QR code
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr.add_data(URL)
qr.make(fit=True)

# Generate QR code with specific colors
image = qr.make_image(
    fill_color = FILL_COLOR,
    back_color = BACK_COLOR
)

# Resize to exactly 300x300 pixels
image = image.resize((X_DIMENSION, Y_DIMENSION))

# Save as PNG
image.save(FILE_NAME, format=IMAGE_FORMAT)

print("QR code successfully generated!")

