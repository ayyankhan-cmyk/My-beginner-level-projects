
from pathlib import Path
import qrcode


def main():
    text = input("Enter text or URL: ").strip()

    if not text:
        print("Error: Please enter some text!")
        return

    filename = input(
        "Enter file name (press Enter for my_qr): "
    ).strip()

    filename = filename or "my_qr"

    # Keep filename safe
    filename = "".join(
        c for c in filename
        if c.isalnum() or c in ("-", "_")
    )

    if not filename:
        filename = "my_qr"

    # Create output folder
    output_folder = Path("generated_qr")
    output_folder.mkdir(exist_ok=True)

    # Create QR code
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )

    qr.add_data(text)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    # Save image
    output_path = output_folder / f"{filename}.png"
    image.save(output_path)

    print("\nQR Code generated successfully!")
    print(f"Saved at: {output_path.resolve()}")


if __name__ == "__main__":
    main()
