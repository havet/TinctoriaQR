#!/usr/bin/env python
# -*- coding: UTF-8 -*-

#       ShowLicense : Show the license file html or text
#		Version: 0.1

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

# Added for finding the license file (in same folder as this program) when using exe created by PyInstaller:
from os import path
import webbrowser

def GPL3 (program, year, author):

    print("")
    print("----------------------------------------------------------------")
    print(program + "  Copyright (C) " + year + " " +  author)
    print("----------------------------------------------------------------")
    print("    This program comes with ABSOLUTELY NO WARRANTY.")
    print("    This is free software, and you are welcome to redistribute it")
    print("    under certain conditions")
    print("")
    #print("Skriv 'L' + ENTER för att visa licensen. Tryck ENTER för att avfärda.")
    sv = input("Type 'L' + ENTER to show the license. Hit RETURN to dismiss:  ")

    if(sv == "L" or sv == "l"):
        webbrowser.open("gpl-3.0.html")
    
    print("")


    
    

