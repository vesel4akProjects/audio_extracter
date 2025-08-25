import moviepy.editor
from sys import exit
from datetime import datetime
from pathlib import Path
import os

def get_audio(filename : str) -> True:

    try:

        video_file = Path(filename)
        video = moviepy.editor.VideoFileClip(filename)
        audio = video.audio
        date = datetime.now()
        name = f"audio_{video_file.stem}_{date}.mp3"
        audio.write_audiofile(name)
        print(f"file was succesfully saved as : {name} in the running directory ({os.getcwd()})")
        return True



    except FileExistsError:
        return print("This file does not exist !")

    except Exception as error:
        return print(f"Runtime error : {str(error)}")
    

if __name__ == "__main__":
    filename = input("Enter the path to the video , that you want to extract : ")
    get_audio(filename)
    exit(0)
    