#!/usr/bin/env python
# -*- coding: UTF-8 -*-

#       CheckURL : Check URL for the depository of Havet: https://github.com/havet
#       or for the site of your choice.
        
#		Version: 0.2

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

import string
from urllib.parse import urlsplit
import sys
import time

#Change to your needs:
target_domain="github.com"
target_site="havet"

def page_name(u:str) -> str:
    o = urlsplit(u)
    path = o.path
    parts = (path.split("/"))
    
    #Change to your needs
    #s = parts[-2]
    s = parts[-1]
    if(s == target_site):
        s = ""
    else:
        s = s.capitalize()
        s = s + "_"
    return s

def characters_allowed(c:str) -> bool:
    #URL enl. RFC 3986
    allowed = string.ascii_letters + string.digits + ":/?#[]@!$&'()*+,;=" + " -._~"
    if all(s in allowed for s in c):
        return True
    else:
        return False
        
def is_URL(u:str) -> bool:
    if characters_allowed(u) == False:
        return False
           
    o = urlsplit(u)

    if(o.scheme and o.netloc):
        return True
    else:
        return False
        
def is_target(u:str) -> bool:
    o = urlsplit(u)
    
    if(o.scheme != "https"):
        return False
        
    if(o.netloc != target_domain):
        return False

    path = o.path
    parts = (path.split("/"))

    #if(parts[1] == "havet"):
    if(parts[1] == target_site):
        return True
    else:
        return False
        
def ToManyTries():
    print("")
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    #print("Felaktig webbadress (URL) angiven flera gånger. Programmet avslutas.")
    print("Incorrect web address (URL) entered multiple times. The program will close.")
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    time.sleep(5)
    sys.exit()