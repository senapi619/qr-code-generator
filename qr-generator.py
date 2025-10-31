import qrcode

def main():
    """
    Main function to generate a QR code from a user-provided URL.
    The QR code is saved as an image file named 'qrcode.png'.
    """

    url = input("Please enter the URL you want to convert to a QR code: ")

    # Configure the QR code with basic settings
    # 'version' controls the size (1 is smallest)
    # 'box_size' is the number of pixels per box
    # 'border' is the thickness of the border
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4,
    )

    # Add the user's URL data to the QR code
    qr.add_data(url)

    # Generate the QR code
    qr.make(fit=True)

    # Create an image from the QR code pattern
    img = qr.make_image(fill_color="black", back_color="white")

    # Save the generated image as a PNG file
    img.save("qrcode.png")

    # Print a confirmation message for the user
    print(f"QR code for '{url}' has been successfully generated and saved as qrcode.png.")

if __name__ == "__main__":
    main()