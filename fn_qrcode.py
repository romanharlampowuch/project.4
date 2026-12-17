import qrcode


def run_qrcode_demo() -> None:
    qr = qrcode.QRCode(border=1)
    qr.add_data("https://github.com")
    qr.make(fit=True)
    print("[qrcode] QR-код для https://github.com:")
    qr.print_ascii(invert=True)