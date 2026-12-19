#!/usr/bin/env python
# -*- coding: UTF-8 -*-

#       TinctoriaQR : Make a QR code for my account at Github: https://github.com/havet
#                     or for the site of your choice.
#
#  		Version: 0.4

#       Copyright (c) 2026 Per Tunedal, Stockholm, Sweden
#       Author: Per Tunedal <info@tunedal.nu>

#       This program is free software: you can redistribute it and/or modify
#       it under the terms of the GNU General Public License as published by
#       the Free Software Foundation, either version 3 of the License, or
#       (at your option) any later version.
#
#       This program is distributed in the hope that it will be useful,
#       but WITHOUT ANY WARRANTY; without even the implied warranty of
#       MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#       GNU General Public License for more details.

#       You should have received a copy of the GNU General Public License
#       along with this program.  If not, see <http://www.gnu.org/licenses/>.

import qrcode
import sys
from PIL import Image
import string
from urllib.parse import urlsplit

# Added for finding the logo (in same folder as this program) when using exe created by PyInstaller:
from os import path
# Wait some seconds before closing by using sleep()
import time 

# Import of my own functions
import ShowLicense
import CheckURL

def Success(n):
    print("")
    print("QR-code created: " + n)
    print("")
    time.sleep(5)
    sys.exit()

 
# Licensmeddelande.
ShowLicense.GPL3 ("TinctoriaQR", "2026", "Per Tunedal")

print("")
#print("VÄLKOMMEN")
print("WELCOME")
print("")
#print("Du ska nu få göra en QR-kod som länkar till någon av Havets depositories på GitHub.")

# N.B. Please change to your own site!
print("You will now make a QR-code with a link to any of Havet's depositories on GitHub.")
print("===================================================================================")
print("")


for i in range(3):
        
    print("")
    #print("Kopiera webbadressen till sida du vill länka till!")
    print("Please copy the web adress you would like to link to!")
    print("-----------------------------------------------------------------")
    print ("")
    #print ("Exempel:")
    print ("Exemple:")
    print ("https://github.com/havet/AESCrypt-PHP")
    print ("")
        
    #adress = input("Ange webbadressen, som QR-koden ska leda till: ")
    adress = input("Enter the web adress you want to put in the QR-code: ")

    # Removing all whitespace characters
    adress = ''.join(char for char in adress if char not in string.whitespace)
       
    # Checking the input
    #===================
        
    # The string should not be unreasonably long
    if len(adress) >= 256:
        print("")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        #print("FEL: Adressen är för lång.")
        print("ERROR: The address is too long.")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print("")
        
        if (i == 2):
            CheckURL.ToManyTries()
        else:
            continue
        
    # Test att bara tillåtna tecken finns i strängen
    # The string my only contain allowed characters
    if CheckURL.characters_allowed(adress) != True:
        print("")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        #print("FEL: Adressen innehåller otillåtna tecken.")
        print("ERROR: The address contains characters not allowed.")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print("")
        
        if (i == 2):
            CheckURL.ToManyTries()
        else:
            continue
            
    if CheckURL.is_URL(adress) != True:
        print("")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        #print("FEL: Felaktig adress. Ej korrekt URL.")
        print("ERROR: Erronous address. The URL is not correct.")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print("")
        
        if (i == 2):
            CheckURL.ToManyTries()
        else:
            continue
            
    if CheckURL.is_target(adress) != True:
        print("")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        #print("FEL: Adressen är inte till avsedd webbplats.")
        print("ERROR: The address doesn't point to the intended website.")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print("")
        
        if (i == 2):
            CheckURL.ToManyTries()
        else:
            continue
    else:
        break
        
# N.B. Change to your needs
# -------------------------

qr_namn = ""
prefix = "Havet"
if(prefix!=""):
    qr_namn = prefix + "_"
    
qr_namn = qr_namn + CheckURL.page_name(adress) # Ta sidnamnet från adressen (länken)

print("") # Make space

#print("Du kommer nu att får fyra (4) val:")
#print("----------------------------------")
#print("Svart qr-kod med vit bakgrund")
#print("Grön qr-kod med vit bakgrund")
#print("Svart qr-kod med genomskinlig bakgrund")
#print("Grön qr-kod med Appells logga i mitten")

print("You will now get four (4) alternatives:")
print("----------------------------------")
print("Black QR-code on white background")
print("Green QR-code on white background")
print("Black QR-code on transparent background")
print("Green QR-code with your logotype in the center")

print("")
#val = input("Vill du ha en vanlig svart QR-kod med vit bakgrund? (Ja/NEJ): ")
val = input("Would you like an ordinary black QR-code on white background? (Yes/NO): ")
#if (val == "J" or val == "j" or val == "ja" or val == "Ja"):
if (val == "Y" or val == "y" or val == "yes" or val == "Yes"):
    qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
    )
    qr.add_data(adress)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color="black", back_color="white")
      
    #Spara
    qr_namn= qr_namn + "QR" + ".png"
    
    qr_img.save(qr_namn)
    
    Success(qr_namn)
    
print("")
#val = input("Vill du istället ha en grön QR-kod med vit bakgrund? (Ja/NEJ): ")
val = input("Would you instead like to have a green QR-kod on white background? (Yes/NO): ")
#if (val == "J" or val == "j" or val == "ja" or val == "Ja"):
if (val == "Y" or val == "y" or val == "yes" or val == "Yes"):

    qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
    )
    qr.add_data(adress)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color=(0, 71, 0), back_color="white")
      
    #Spara
    qr_namn= qr_namn + "QR_green" + ".png"
   
    qr_img.save(qr_namn)
    
    Success(qr_namn)
    
print("")
#print("QR-kod med genomskinlig bakgrund används på enfärgade bakgrunder.")
print("A QR-kod on a transparent background is used on monochrome backgrounds.") 
print("-------------------------------------------------------------------------")   
#val = input("Vill du istället ha en svart QR-kod med genomskinlig bakgrund? (Ja/NEJ): ")
val = input("Would you instead like to have a black QR-code on transparent background? (Yes/No): ")
#if (val == "J" or val == "j" or val == "ja" or val == "Ja"):
if (val == "Y" or val == "y" or val == "yes" or val == "Yes"):
    # Medium error correction
    qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
    )
    qr.add_data(adress)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color="black", back_color="transparent")
      
    #Spara
    qr_namn= qr_namn + "QR_transp" + ".png"
   
    qr_img.save(qr_namn)
    
    Success(qr_namn)
    
print("")    
#val = input("Vill du istället ha en grön QR-kod med Appells logga i mitten och vit bakgrund? (Ja/NEJ): ")
val = input("Would you instead like to have a green QR-code with your logotype in the center and white background? (Yes/NO): ")

#if (val == "N" or val == "n" or val == "nej" or val == "Nej" or val == ""):
if (val == "N" or val == "n" or val == "no" or val == "No" or val == ""):

    print("")
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    #print("Ingen QR-kod vald. Programmet avslutas.")
    print("No QR-code choosen. The program will be terminated.")
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    time.sleep(5)
    sys.exit()

#Indata
# For finding the logo when using exe created by PyInstaller:
#logo_path = path.abspath(path.join(path.dirname(__file__), 'Appellogo.png')) # Sökväg till loggan (samma katalog)

#Please change to your own logotype!
# ----------------------------------

logo_path = path.abspath(path.join(path.dirname(__file__), 'Tinctoria.png')) # Path to your logotype (same folder as the program)
     
# -------- Settings --------
qr_size = 1000              # Target size for the QR-code (px)
logo_scale = 0.25           # The size of the logotype compared to the QR-code
fill = (0, 71, 0)           # Colour of the QR-code (usually the same colour as the logotype)
back = "white"              # Background colour

# -------- Create QR-code --------
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
    box_size=10,
    border=4,
)

qr.add_data(adress)
qr.make(fit=True)

qr_img = qr.make_image(
    fill_color=fill,
    back_color=back
).convert("RGBA")

# Scale the QR-code to the requested size
qr_img = qr_img.resize((qr_size, qr_size), Image.LANCZOS)

# -------- Add the logotype --------
logo = Image.open(logo_path).convert("RGBA")

logo_size = int(qr_size * logo_scale)
logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

# Center the logotype
pos = (
    (qr_img.size[0] - logo.size[0]) // 2,
    (qr_img.size[1] - logo.size[1]) // 2
)

qr_img.paste(logo, pos, mask=logo)

# -------- Save the QR-code --------
qr_namn= qr_namn + "QR_logo_green" + ".png"

qr_img.save(qr_namn)

print("")
print("QR-code created: " + qr_namn)
print("")
time.sleep(5)
