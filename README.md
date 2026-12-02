# QR Code Generator

## Description:

Generates a QR code from a hardcoded URL and saves it as a 300x300 PNG image in black and white.

## Requirements:
    - Ubuntu Linux
    - Python 3
    - qrcode[pil]

### Installation (Ubuntu):
    1. Install Python and virtual environment support:

       ```bash
       sudo apt update
       sudo apt install python3 python3-pip python3-venv -y
       ```

    2. Create a virtual environment:

       ```bash
       python3 -m venv venv
       ```

    3. Activate the virtual environment:

       ```bash
       source venv/bin/activate
       ```

    4. Install required Python package:

       ```bash
       pip install "qrcode[pil]"
       ```
       
### Set parameters inside the code

Base parameters:
    - URL = "https://..."
    - IMAGE_FORMAT = "PNG"
    - FILE_NAME = "qrcode" + ".png"
    - X_DIMENSION = 300
    - Y_DIMENSION = 300
    - FILL_COLOR = "black"
    - BACK_COLOR = "white"

### Execution:

Run the script:

    ```bash
    python3 qr_generator.py
    ```

### Output:

qrcode.png

    - Image dimensions: `300x300` pixels
    - Image format: `PNG`
    - Foreground: `Black`
    - Background: `White`
    - Logo/Icon: `None`

### Deactivate virtual environment when finished:

```bash
deactivate
```
