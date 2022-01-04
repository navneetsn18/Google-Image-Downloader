# get all subfolder names in a folder

import os
import argparse

if __name__=="__main__":
    parser = argparse.ArgumentParser(description='Get all subfolder names in a folder.')
    parser.add_argument('-f', '--folder', help='Folder name', required=True)
    args = parser.parse_args()
    folder = args.folder
    print(folder)
    for root, dirs, files in os.walk(folder):
        for name in dirs:
            print("<div class='text-center'><h1 align='center' class='h1'>"+name+"</h1>")
            for i in range(1,21):
                print("<img src='/images/"+name+"/"+str(i)+".jpg' class='rounded border border-4' loading='lazy'/>")
            print("</div></br>")