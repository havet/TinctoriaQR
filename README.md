TinctoriaQR

Yet another QR Code Generator.

A simple Python program to make a QR code for the site of your choice. The published version makes a QR code for my account at Github: https://github.com/havet

You have to change it for your needs.

You will get four (4) alternatives:

1. Black QR-code on white background
2. Green QR-code on white background (change to your favorite colour)
3. Black QR-code on transparent background
4. Green QR-code with your logotype in the center (change to your favorite colour)

This is an adaptation of a work for a small association. As the users are old people 80+ it had to be simple and check the input thoroughly.
It is prepared to be packaged with PyInstaller in an exe-file for use in Windows.

More information about Pyinstaller at https://pyinstaller.org/en/stable/

Install it with:

pip install pyinstaller

Usage:

python -m PyInstaller -i Tinctoria_256.ico -F --add-data Tinctoria.png:. --add-data gpl-3.0.html:. TinctoriaQR.py

You will find the result in the new folder: dist

You can run PyInstaller with similar parameters when you have changed TinctoriaQR to your needs. Please don't forget the TinctoriaQR logotype: Tinctoria_256.ico.

As a demonstration you can use the exe-file in the dist folder.

Contributions are welcome. Just make a fork, make a pull request and I will merge as soon as possible.
